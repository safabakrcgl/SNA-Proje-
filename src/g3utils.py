"""Grup 3 ortak yardımcı fonksiyonları.

Kullanım (notebook `grup3/notebooks/` içindeyken):

    import sys; sys.path.insert(0, "../src")
    import g3utils as g3
    edges = g3.load_edges()
    crim = g3.filter_edges(edges, branch="criminal")

Bu dosyayı sadece Safa değiştirir. Değişiklik isteğini gruba yaz.
"""
from __future__ import annotations

import os
from pathlib import Path

import numpy as np
import pandas as pd

# ---------------------------------------------------------------- sabitler
SEED = 2026
BRANCHES = ("criminal", "civil")
MIN_DECISIONS = 10

# Gold örneklemin dönemleri. Grup 5 resmi dönemleri açıklayınca BURADA güncellenir.
PERIODS = {
    "2006-2010": (2006, 2010),
    "2011-2016": (2011, 2016),
    "2017-2025": (2017, 2025),
}

# Anotasyon kodları (hoca başka format verirse burası değişir)
VERDICTS = ("correct", "wrong_law", "wrong_article", "not_statute")

# ---------------------------------------------------------------- yollar
REPO_ROOT = Path(__file__).resolve().parents[1]          # .../grup3
DATA_ROOT = Path(os.environ.get("G3_DATA", REPO_ROOT.parent)).resolve()
GOLD_DIR = DATA_ROOT / "T7_gold_sample"
ANNOT_DIR = REPO_ROOT / "annotations"
OUT_DIR = REPO_ROOT / "outputs"
PRIVATE_DIR = OUT_DIR / "private"

if not (DATA_ROOT / "T1_decisions.csv").exists():
    raise FileNotFoundError(
        f"Veri bulunamadı: {DATA_ROOT}. Repo, veri klasörünün içine 'grup3' adıyla "
        "klonlanmalı (cse4081_student_data_v1/grup3) ya da G3_DATA ortam değişkeni "
        "veri klasörünü göstermeli."
    )


def rng(seed: int = SEED) -> np.random.Generator:
    """Sabit tohumlu rastgele sayı üreteci."""
    return np.random.default_rng(seed)


# ---------------------------------------------------------------- yükleyiciler
def _read(name: str, **kw) -> pd.DataFrame:
    return pd.read_csv(DATA_ROOT / name, low_memory=False, **kw)


def load_decisions(yargitay_only: bool = True) -> pd.DataFrame:
    df = _read("T1_decisions.csv")
    if yargitay_only:
        df = df[df["is_yargitay"] == 1]
    return df.reset_index(drop=True)


def load_edges(yargitay_only: bool = True) -> pd.DataFrame:
    """Ana kenar listesi: decision_id, article_id, n_mentions, branch, karar_year_clean."""
    df = _read("bipartite_article_level.csv")
    if yargitay_only:
        df = df[df["is_yargitay"] == 1]
    df = df.copy()
    df["law_id"] = df["article_id"].map(law_of)
    return df.reset_index(drop=True)


def load_references() -> pd.DataFrame:
    return _read("T2_references.csv")


def load_laws() -> pd.DataFrame:
    return _read("T3_laws.csv", dtype={"law_id": str})


def load_articles() -> pd.DataFrame:
    return _read("T4_articles.csv", dtype={"law_id": str})


def load_chambers() -> pd.DataFrame:
    return _read("T5_chambers.csv")


def load_coverage() -> pd.DataFrame:
    return _read("coverage_chamber_year.csv")


def load_law_level() -> pd.DataFrame:
    return _read("law_level_mentions.csv", dtype={"law_id": str})


def load_gold() -> dict[str, pd.DataFrame]:
    """Gold örneklem: decisions (metinli), refs (kontrol edilecek atıflar), assignment."""
    return {
        "decisions": pd.read_csv(GOLD_DIR / "gold_decisions.csv"),
        "refs": pd.read_csv(GOLD_DIR / "gold_references_to_check.csv", dtype={"law_id": str}),
        "assignment": pd.read_csv(GOLD_DIR / "gold_assignment.csv"),
    }


_TR = str.maketrans("ıİşŞğĞüÜöÖçÇâÂîÎ", "iisSgGuUoOcCaAiI")


def normalize_name(name) -> str:
    """Ad yazım farklarını giderir: 'Ömer  Faruk AYDIN' -> 'omer faruk aydin'."""
    return " ".join(str(name).translate(_TR).lower().split())


def load_assignment() -> pd.DataFrame:
    """İsim bazlı anotasyon dağılımı: decision_id, anotator_1, anotator_2 (300 satır).

    Sınıfta S-kodu kullanılmıyor; herkes `annotator` sütununa adını soyadını yazar.
    """
    return pd.read_csv(ANNOT_DIR / "anotasyon_dagilimi.csv", encoding="utf-8-sig")


def my_gold_decisions(name: str) -> pd.DataFrame:
    """Bir öğrencinin (ör. 'Safa Bakırcıoğlu') anotasyon yapacağı kararlar (24 veya 30)."""
    a = load_assignment()
    n = normalize_name(name)
    mask = (a["anotator_1"].map(normalize_name) == n) | (a["anotator_2"].map(normalize_name) == n)
    if not mask.any():
        raise ValueError(f"'{name}' anotasyon_dagilimi.csv içinde yok; adını listedeki gibi yaz.")
    return a[mask].reset_index(drop=True)


# ---------------------------------------------------------------- yardımcılar
def law_of(article_id: str) -> str:
    """'5237:53' -> '5237'"""
    return str(article_id).split(":", 1)[0]


def assign_period(year) -> str | None:
    if pd.isna(year):
        return None
    y = int(year)
    for name, (lo, hi) in PERIODS.items():
        if lo <= y <= hi:
            return name
    return None


def boilerplate_ids() -> set[str]:
    """Hocanın çıkarılmasını istediği 55 candidate_boilerplate madde."""
    a = load_articles()
    return set(a.loc[a["candidate_boilerplate"] == 1, "article_id"])


def filter_edges(
    edges: pd.DataFrame,
    branch: str | None = None,
    period: str | None = None,
    min_decisions: int = MIN_DECISIONS,
    drop_boilerplate: bool = True,
) -> pd.DataFrame:
    """Proje kurallarını uygular.

    - branch: 'criminal' / 'civil' / None (hepsi)
    - period: PERIODS anahtarı / None (2006-2025 dışı da dahil tüm yıllar)
    - min_decisions: madde, FİLTRELENMİŞ kümede en az bu kadar farklı kararda geçmeli
    - drop_boilerplate: 55 boilerplate maddeyi çıkar
    """
    e = edges
    if branch is not None:
        e = e[e["branch"] == branch]
    if period is not None:
        lo, hi = PERIODS[period]
        e = e[e["karar_year_clean"].between(lo, hi)]
    if drop_boilerplate:
        e = e[~e["article_id"].isin(boilerplate_ids())]
    if min_decisions and min_decisions > 1:
        n = e.groupby("article_id")["decision_id"].nunique()
        e = e[e["article_id"].isin(n[n >= min_decisions].index)]
    return e.reset_index(drop=True)


def wilson_ci(k: int, n: int, alpha: float = 0.05) -> tuple[float, float]:
    """Oran için Wilson güven aralığı."""
    from statsmodels.stats.proportion import proportion_confint
    if n == 0:
        return (np.nan, np.nan)
    return proportion_confint(k, n, alpha=alpha, method="wilson")


# ---------------------------------------------------------------- çıktı kaydetme
_TEXT_COLS = {"raw_text", "decision_text", "v0_string"}


def save_table(df: pd.DataFrame, name: str, private: bool = False) -> Path:
    """outputs/ altına csv kaydeder. Karar metni içeren tablolar private/ klasörüne gider."""
    has_text = bool(_TEXT_COLS & set(df.columns))
    if has_text and not private:
        raise ValueError(
            f"{name}: tabloda karar metni sütunu var {_TEXT_COLS & set(df.columns)}. "
            "private=True ile kaydet (repoya girmez)."
        )
    target = (PRIVATE_DIR if private else OUT_DIR) / name
    target.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(target, index=False)
    return target


def save_fig(fig, name: str, dpi: int = 300) -> Path:
    target = OUT_DIR / name
    target.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(target, dpi=dpi, bbox_inches="tight")
    return target
