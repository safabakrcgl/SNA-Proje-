"""Hakem kararlarını işler ve finaldeki her şeyi yeniler.

Kullanım (grup3/ içinden):
    .venv/bin/python src/finalize.py            # kararları işle, 01-04 ve 08'i çalıştır, sunum + rehber + rapor + paket
    .venv/bin/python src/finalize.py --check    # yalnızca hakem CSV'lerini kontrol et, hiçbir şeyi değiştirme

Hakem CSV'leri veri kökünde (grup3'ün bir üstü) hakem_*.csv adıyla durmalı. Program yalnızca boş
verdict_final hücrelerini doldurur, dolu olanların üzerine yazmaz. Git'e dokunmaz.
"""
import csv
import io
import os
import re
import shutil
import subprocess
import sys
import time
from collections import defaultdict
from pathlib import Path

G3 = Path(__file__).resolve().parents[1]
DATA = Path(os.environ.get('G3_DATA', G3.parent)).resolve()
SHEET = G3 / 'outputs/private/01_conflicts_to_review.csv'
OK = {'extracted': {'correct', 'wrong_law', 'wrong_article', 'not_statute'}, 'missed': {'confirmed', 'rejected'}}
key = lambda x: (x['conflict_type'], x['decision_id'], x['ref_seq'], x['law_id'], x['article'])


def merge(write):
    rd = csv.DictReader(open(SHEET, encoding='utf-8', newline=''))
    fields, rows = rd.fieldnames, list(rd)
    by = {key(x): x for x in rows}
    system = defaultdict(set)
    for x in csv.DictReader(open(G3 / 'outputs/01_gold_merged.csv', encoding='utf-8-sig')):
        system[x['decision_id']].add(x['article_id'])
    bad, warn, new = [], [], {}
    for f in sorted(G3.parent.glob('hakem_*.csv')):
        for x in csv.DictReader(open(f, encoding='utf-8-sig')):
            k, v = key(x), (x['verdict_final'] or '').strip()
            tag = f'{f.name}: {k[1]} {k[3]}:{k[4]} = {v or "BOŞ"}'
            o = by.get(k)
            if o is None:
                bad.append(tag + ' -> çizelgede böyle bir satır yok'); continue
            if o['verdict_final'].strip():
                if v and v != o['verdict_final'].strip():
                    warn.append(tag + f' -> çizelgede zaten {o["verdict_final"]}, değiştirilmedi')
                continue
            if not v:
                warn.append(tag + ' -> karar girilmemiş'); continue
            if v not in OK[k[0]]:
                bad.append(tag + ' -> geçersiz etiket'); continue
            if x['hakem'] in (o['annotator_1'], o['annotator_2']):
                bad.append(tag + ' -> hakem bu kararı daha önce etiketlemiş'); continue
            if k[0] == 'missed' and v == 'confirmed' and o['article_id'] in system[k[1]]:
                bad.append(tag + ' -> sistem bu atıfı zaten bulmuş, eksik sayılamaz. Hakeme sor, uygunsa dosyada "rejected" yap'); continue
            if new.get(k, v) != v:
                bad.append(tag + ' -> iki dosyada farklı karar var'); continue
            new[k] = v
    for k, v in new.items():
        by[k]['verdict_final'] = v
    left = [f'{x["conflict_type"]} {x["decision_id"]} {x["law_id"]}:{x["article"]}' for x in rows if not x['verdict_final'].strip()]
    print(f'Yeni karar: {len(new)}. Boş kalan: {len(left)} / {len(rows)}.')
    for t, L in (('NOT', warn), ('SORUN', bad), ('BOŞ', left)):
        for m in L: print(f'  {t}: {m}')
    if bad:
        sys.exit('Sorunlu satırlar düzeltilmeden devam edilmedi. Hiçbir şey değişmedi.')
    if write and new:
        b = SHEET.parent / ('yedek_' + time.strftime('%Y-%m-%d_%H%M%S')); b.mkdir()
        shutil.copy2(SHEET, b)
        o = io.StringIO(); w = csv.DictWriter(o, fields, lineterminator='\n'); w.writeheader(); w.writerows(rows)
        SHEET.write_text(o.getvalue(), encoding='utf-8')


def start(args, cwd):
    return subprocess.Popen([sys.executable, '-W', 'ignore', *map(str, args)], cwd=cwd, env={**os.environ, 'G3_MODE': 'REAL', 'G3_DATA': str(DATA), 'MPLBACKEND': 'Agg'},
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)


def finish(*procs):
    for p in procs:
        out, _ = p.communicate()
        if p.returncode:
            sys.exit(out[-3000:] + '\nDURDU: yukarıdaki adım hata verdi.')
        print('\n'.join('  ' + l for l in out.split('\n') if re.match(r'OK |report:|A third|Preliminary', l)))


def notebooks(*names):
    return start([G3 / 'src/run_notebooks.py', *names], G3 / 'notebooks')


def package():
    """Teslim klasörü: karar metni, ham veri ve hakem dosyası içermez."""
    D = G3.parent / 'teslim_final'
    if D.exists(): shutil.rmtree(D)
    (D / 'notebooks').mkdir(parents=True); (D / 'outputs').mkdir(); (D / 'src').mkdir()
    for n in ('Group3_Final_Presentation.pdf', 'Group3_Final_Presentation.pptx', 'Group3_Final_Report.pdf'):
        shutil.copy2(G3 / 'sunum_final' / n, D)
    shutil.copy2(G3 / 'output/pdf/00_analysis_plan.pdf', D / 'Group3_Analysis_Plan.pdf')
    shutil.copy2(G3 / 'docs/06_data_issues.md', D / 'Group3_Data_Issues.md')
    shutil.copy2(G3 / 'requirements.txt', D)
    for f in (G3 / 'notebooks').glob('0*.ipynb'): shutil.copy2(f, D / 'notebooks')
    for f in (G3 / 'outputs').glob('0*.*'): shutil.copy2(f, D / 'outputs')
    for n in ('g3utils.py', 'named_annotations.py', 'progress_figures.py', 'run_notebooks.py'): shutil.copy2(G3 / 'src' / n, D / 'src')
    for f in (D / 'outputs').glob('*.csv'):
        assert not {'raw_text', 'decision_text', 'v0_string'} & set(open(f, encoding='utf-8-sig').readline().strip().split(',')), f
    z = shutil.make_archive(str(G3.parent / 'CSE4081SNA_F26_ProjectFinalPresentation_group3'), 'zip', D)
    print('  paket:', z)


if __name__ == '__main__':
    sys.stdout.reconfigure(line_buffering=True)
    check = '--check' in sys.argv
    merge(write=not check)
    if check: sys.exit()
    print('Notebook 01-04'); finish(notebooks('01_merge_annotations.ipynb'))
    finish(notebooks('02_kappa.ipynb'), notebooks('03_precision_recall.ipynb', '04_error_classes.ipynb'))
    print('Notebook 08 (birkaç dakika sürer)'); finish(notebooks('08_top50_robustness.ipynb'))
    print('Sunum, rehber ve rapor'); finish(start(['sunum_final/build_final.py'], G3)); finish(start(['sunum_final/build_report.py'], G3))
    package()
    print('Bitti. git status ile değişiklikleri gör, sonra commit et.')
