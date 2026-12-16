"""İsim bazlı atamalar ve kısmi teslimler."""
import unicodedata
import pandas as pd
import g3utils as g3


def normalize(value):
    return g3.normalize_name(unicodedata.normalize("NFC", str(value)).replace("_", " "))


def assignments(decisions):
    df = g3.load_assignment().rename(columns={"anotator_1":"annotator_1", "anotator_2":"annotator_2"})
    if df.decision_id.duplicated().any() or set(df.decision_id) != set(decisions.decision_id):
        raise ValueError("Atama listesi her gold kararı tam bir kez içermeli.")
    a, b = df.annotator_1, df.annotator_2
    names = pd.concat([a,b]).drop_duplicates()
    if names.isna().any() or names.map(normalize).duplicated().any() or (a.map(normalize)==b.map(normalize)).any():
        raise ValueError("Boş, çakışan veya aynı karara iki kez atanmış isim.")
    return df


def submissions(folder, names, corrections):
    lookup = {normalize(n):n for n in names}
    for alias, name in corrections.items():
        if name not in names:
            raise ValueError(name)
        lookup[normalize(alias)] = name
    files, issues = {}, []
    for kind in ("annot", "missed"):
        for path in sorted(folder.glob(kind + "_*.csv")):
            def issue(reason, who="", did=""):
                issues.append(dict(annotator=who, file_type=kind, decision_id=did,
                                   ref_seq=None, issue_type=reason, detail=path.name))
            try:
                data = pd.read_csv(path, dtype=str, encoding="utf-8-sig", sep=None, engine="python")
            except (ValueError, UnicodeError) as exc:
                issue(str(exc))
                continue
            if "annotator" not in data:
                issue("missing_annotator")
                continue
            if data.empty:
                # Başlık dışında kayıt yoksa yalnızca dosya adı kullanılabilir.
                name = lookup.get(normalize(path.stem.split("_",1)[1]))
                if name:
                    files.setdefault((kind,name), []).append(data)
                else:
                    issue("unknown_empty_file")
                continue
            canonical = data.annotator.fillna("").map(normalize).map(lookup)
            for _, row in data[canonical.isna()].iterrows():
                issue("unknown_name",row.annotator,row.get("decision_id",""))
            for name, group in data.groupby(canonical):
                files.setdefault((kind,name), []).append(group.assign(annotator=name))
    return {k:pd.concat(v,ignore_index=True) for k,v in files.items()}, issues
