"""18 Aralık Türkçe sunumunu üretir: sunum_18_aralik_TR.pptx ve sunum_18_aralik_TR.pdf.

Önce figures_tr.py çalıştırılmalı. Yerleşim inç cinsinden tek bir listede tanımlı;
aynı liste hem PPTX hem HTML (Chrome ile PDF) için kullanılıyor.
"""
import html
import subprocess
from dataclasses import dataclass
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
FIG = HERE / 'figures'
W, H = 13.333, 7.5
PAPER, INK, WINE, OCHRE, MUTED, DARK = '#FCF8F0', '#412D24', '#772330', '#A9622F', '#6B5446', '#521622'
BAND = '#EFE3D6'
FONT = 'Georgia'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'


@dataclass
class Text:
    x: float
    y: float
    w: float
    h: float
    text: str
    size: float = 18
    color: str = INK
    bold: bool = False
    italic: bool = False
    align: str = 'left'
    valign: str = 'top'


@dataclass
class Img:
    path: Path
    x: float
    y: float
    w: float
    h: float


@dataclass
class Rect:
    x: float
    y: float
    w: float
    h: float
    fill: str


def fit(path, x, y, w, h):
    """Görseli oranını bozmadan kutunun ortasına yerleştirir."""
    iw, ih = Image.open(path).size
    s = min(w / iw, h / ih)
    nw, nh = iw * s, ih * s
    return Img(path, x + (w - nw) / 2, y + (h - nh) / 2, nw, nh)


def header(title, subtitle=None):
    els = [Text(.73, .5, 12, .75, title, 32, WINE, bold=True)]
    if subtitle:
        els.append(Text(.75, 1.33, 12, .45, subtitle, 17, MUTED))
    return els


def foot(text):
    return [Text(.75, 6.82, 11.3, .3, text, 9, MUTED, italic=True)]


def rows(items, top=2.25, step=1.42):
    els = []
    for i, (n, head, body) in enumerate(items):
        y = top + i * step
        els += [Text(.75, y, 2.0, .6, n, 28, WINE, bold=True),
                Text(2.65, y + .05, 3.0, .5, head, 21, INK, bold=True),
                Text(5.72, y, 6.9, 1.0, body, 16.5, MUTED)]
    return els


def stats(items, x=6.6, top=2.3, step=1.12):
    els = []
    for i, (n, label, col) in enumerate(items):
        y = top + i * step
        els += [Text(x, y - .12, 1.4, .7, n, 30, col, bold=True, align='right'),
                Text(x + 1.75, y, 4.2, .5, label, 19, INK)]
    return els


def table():
    cols = [(.75, 2.2, 'Dava türü', 'left'), (2.95, 1.95, 'Atıf', 'right'),
            (4.9, 4.0, 'Precision (%95 GA)', 'right'), (8.9, 3.67, 'Recall (%95 GA)', 'right')]
    data = [('Ceza', '559', '%95  (93–97)', '%85  (81–89)'),
            ('Hukuk', '325', '%89  (84–93)', '%82  (77–86)'),
            ('Genel', '884', '%93  (91–95)', '%84  (81–87)')]
    top, rh = 2.33, .92
    els = [Rect(.75, top, 11.82, .72, WINE), Rect(.75, top + .72 + 2 * rh, 11.82, rh, BAND)]
    for x, w, label, al in cols:
        els.append(Text(x + .2, top, w - .4, .72, label, 15.5, PAPER, bold=al == 'left', align=al, valign='middle'))
    for r, vals in enumerate(data):
        y = top + .72 + r * rh
        last = r == 2
        for (x, w, _, al), v in zip(cols, vals):
            els.append(Text(x + .2, y, w - .4, rh, v, 18, WINE if last else INK,
                            bold=last or al == 'left', align=al, valign='middle'))
    return els


def build():
    S = []
    S.append([
        Rect(0, 0, 7.8, H, DARK),
        Text(.75, .72, 6.8, .4, 'CSE4081     Grup 3     Ara sunum', 15.5, PAPER),
        Text(.75, 1.75, 6.9, 2.6, 'Yargıtay’ın atıf ağı\nne kadar güvenilir?', 44, PAPER, bold=True),
        Text(.75, 4.75, 6.9, .4, 'Yargıtay kararlarındaki kanun atıfları', 17, PAPER),
        Text(.75, 5.55, 6.9, .7, 'Safa Bakırcıoğlu, Umut Çağlar Çelik, Kutluay Talay,\nErol Kahyaoğlu ve Kerem Adalı', 14.5, PAPER),
        Text(.75, 6.55, 6.9, .4, '18 Aralık 2026', 15, PAPER, italic=True),
        fit(FIG / 'terazi.png', 8.1, .8, 5.0, 5.7),
    ])
    S.append(header('Grup 3’ün görevi', 'Veri kalitesi ve duyarlılık')
             + rows([('01', 'Doğruluk', 'Öğrenci incelemelerini karşılaştırıyor, farkları çözüyor ve hataları ölçüyoruz.'),
                     ('02', 'Kapsam', 'Kararların ne sıklıkla madde atfı yaptığını daire ve yıl bazında inceliyoruz.'),
                     ('03', 'Duyarlılık', 'Hataların ilk 50 madde ve kanun sıralamasını nasıl etkilediğini test ediyoruz.')])
             + foot('Veri sorunlarını hocamıza bildiriyoruz.'))
    S.append(header('Tek bir hata ağı nasıl değiştirir?', '2020 tarihli bir hukuk kararı 364. maddeye atıf yapıyor') + [
        Text(.75, 2.4, 6.5, .4, 'Sistemin çıktısı', 16, MUTED),
        Text(.75, 2.85, 6.8, .7, '5311 sayılı Kanun, md. 364', 30, INK, bold=True),
        Text(.75, 3.95, 6.5, .4, 'İki değerlendiricinin düzeltmesi', 16, MUTED),
        Text(.75, 4.4, 6.8, .7, '2004 sayılı Kanun, md. 364', 30, WINE, bold=True),
        Text(.75, 5.85, 6.5, .45, 'Yanlış kanun, yanlış bir bağlantı oluşturur.', 18, MUTED, italic=True),
        fit(FIG / 'ag.png', 7.25, 1.75, 5.6, 5.1),
    ])
    S.append(header('300 kararın her birini iki kişi inceledi',
                    '23 öğrencinin tamamı incelemesini gönderdi. 884 atfın her birinin iki etiketi var.')
             + [fit(FIG / 'halka.png', 1.05, 2.15, 4.4, 4.4)]
             + stats([('300', 'İki değerlendirici', WINE), ('0', 'Tek değerlendirici', OCHRE),
                      ('0', 'Henüz incelenmedi', MUTED)], top=2.95)
             + foot('01_merge_annotations.ipynb  ·  Ceza ve hukuk kararları, 2006–2025. Atanan 600 incelemenin tamamı tamamlandı.'))
    S.append(header('Değerlendiriciler 884 atfın 860’ında anlaştı',
                    'İki değerlendirici 270 ceza ve hukuk kararındaki atıfları kontrol etti, 2006–2025')
             + [fit(FIG / 'kappa.png', .55, 2.1, 8.6, 4.1),
                Text(9.55, 2.35, 3.4, .9, '%97', 44, WINE, bold=True),
                Text(9.55, 3.3, 3.4, .4, 'Gözlenen uyum', 17, INK),
                Text(9.55, 4.2, 3.4, .9, '%89', 44, MUTED, bold=True),
                Text(9.55, 5.15, 3.4, .4, 'Şansla beklenen uyum', 17, INK)]
             + foot('02_kappa.ipynb  ·  Değerlendiriciler dört etiketten birini seçti. 24 görüş ayrılığını üçüncü bir kişi inceleyecek.'))
    S.append(header('Precision ceza kararlarında daha yüksek', 'Katı puanlamaya göre ön sonuçlar, 2006–2025')
             + table()
             + [Text(.75, 6.05, 11.8, .45, 'Esnek puanlamada genel precision %95, recall %88 oldu.', 17, MUTED, italic=True)]
             + foot('03_precision_recall.ipynb  ·  Karar düzeyinde bootstrap aralıkları. Tüm atıflar iki kez incelendi. Görüş ayrılıkları henüz çözülmedi.'))
    S.append(header('63 hatanın 31’i yanlış kanundan kaynaklandı',
                    'Katı puanlama, 884 ceza ve hukuk atfı, 2006–2025')
             + [fit(FIG / 'hatalar.png', .55, 2.3, 7.4, 3.9),
                Text(8.85, 2.75, 4.0, 1.1, '119', 54, WINE, bold=True),
                Text(8.85, 4.1, 4.1, .9, 'değerlendiricilerin eksik diye\nişaretlediği ek atıf', 18, INK),
                Text(8.85, 5.4, 4.1, .4, '85’ini iki değerlendirici de işaretledi.', 15, MUTED, italic=True)]
             + foot('04_error_classes.ipynb  ·  Yanlış kanun hatalarının 14’ü ceza, 17’si hukuk kararlarında.'))
    S.append(header('Atıf kapsamı daireden daireye değişiyor',
                    'En az bir kanun atfı içeren kararların oranı, 2006–2025. Gri hücrelerde veri yok.')
             + [fit(FIG / 'kapsam.png', .65, 1.85, 12.2, 4.75),
                Text(.75, 6.45, 12, .38, 'Ceza kararlarında kapsam 2024’te %62 iken 2025’te %1,8’e düştü. Nedeni henüz belirsiz.',
                     16, WINE, bold=True)]
             + [Text(.75, 6.9, 11.3, .3, '05_coverage.ipynb ve 06_data_issues.ipynb  ·  Genel kurullar hariç 60.579 ceza ve 38.502 hukuk kararı.',
                     9, MUTED, italic=True)])
    S.append(header('İki yöntem ilk 10 ceza kanununun 9’unda örtüştü',
                    'Kanunları doğrudan ve madde puanlarının toplamıyla sıraladık; ceza ve hukuk, 2006–2025')
             + [fit(FIG / 'siralama.png', .6, 2.0, 12.2, 4.65)]
             + foot('07_top50_article_vs_law.ipynb  ·  Rastgele seçilen iki ilk 50 listesi ortalama 5 ceza veya 7 hukuk maddesini paylaşırdı.'))
    S.append(header('Kalıp atıflar ceza ilk 50’sini baştan değiştirdi',
                    'İki PageRank ilk 50 listesinde de yer alan madde sayısı, 2006–2025')
             + [fit(FIG / 'kalip.png', .6, 2.1, 12.2, 4.4)]
             + foot('07_top50_article_vs_law.ipynb  ·  Ceza ve hukuk, 2006–2025. Ana analiz 55 kalıp maddeyi dışarıda bırakıyor.'))
    S.append(header('Simülasyonda hukuk sıralaması daha çok değişti',
                    'Rastgele atıf hatalarından sonra PageRank’e göre ilk 50 madde, 2006–2025')
             + [fit(FIG / 'saglamlik.png', .6, 1.95, 12.2, 4.75)]
             + foot('08_top50_robustness.ipynb  ·  Gölgeli alan her oran için 100 simülasyonun ortadaki %95’i. Kesikli çizgiler null model ortalaması.'))
    S.append(header('Sonuçlar nasıl yeniden üretilir?',
                    '01–08 notebook’ları sabit 2026 rastgele başlangıç değeriyle sırayla çalıştırılır')
             + rows([('01–04', 'İnceleme kalitesi', 'İncelemeler birleştirilir, hatalar sınıflandırılır. %95 aralıklar için 1.000 bootstrap örneği kullanılır.'),
                     ('05–06', 'Kapsam', 'Daireler yıllara göre karşılaştırılır. Tarihler ve kanun numaraları kontrol edilir.'),
                     ('07–08', 'Sıralamalar', '55 kalıp madde çıkarılır. Madde başına en az 10 karar şartı aranır. Her hata oranı için 100 simülasyon yapılır.')])
             + foot('Ceza ve hukuk, 2006–2025. karar_year_clean kullanıldı; her dal için ayrı ağ kuruldu.'))
    S.append(header('Dönemlere göre precision ve recall',
                    '300 kararda katı puanlama, %95 bootstrap güven aralıkları')
             + [fit(FIG / 'pr_donem.png', .45, 1.95, 12.4, 4.8)]
             + foot('03_precision_recall.ipynb  ·  Her grupta 50 karar var. Örneklemde 2025 kararı yok.'))
    S.append(header('29 Aralık’a kadar sonraki adımlar', 'Ceza ve hukuk kararları için ön sonuçlar, 2006–2025') + [
        Text(.75, 2.45, 7.5, 1.7, '%93 precision\n%84 recall', 44, WINE, bold=True),
        Text(.75, 4.75, 7.6, .9, '24 atıf etiketi ve 34 olası eksik atıf olmak üzere\n58 görüş ayrılığı çözülecek.', 18, INK),
        Text(.75, 6.45, 9.0, .45, 'Ardından sonuçları güncelleyip veri sorunlarını hocamıza bildireceğiz.', 17, MUTED, italic=True),
        fit(FIG / 'kitaplar.png', 8.55, 2.75, 4.0, 2.65),
    ])
    S.append([Rect(0, 0, W, H, DARK),
              Text(0, 2.75, W, 1.3, 'Teşekkürler', 60, PAPER, bold=True, align='center', valign='middle'),
              Text(0, 4.1, W, .6, 'Sorularınız?', 22, PAPER, italic=True, align='center', valign='middle')])
    n = len(S)
    for i, s in enumerate(S, 1):
        dark = isinstance(s[0], Rect) and s[0].w == W
        s.append(Text(11.6, 7.05, 1.45, .3, f'{i} / {n}', 10, PAPER if dark else WINE, align='right'))
    return S


def to_pptx(slides, path):
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
    from pptx.enum.shapes import MSO_SHAPE

    rgb = lambda h: RGBColor.from_string(h.lstrip('#'))
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(W), Inches(H)
    for els in slides:
        sl = prs.slides.add_slide(prs.slide_layouts[6])
        sl.background.fill.solid()
        sl.background.fill.fore_color.rgb = rgb(PAPER)
        for e in els:
            box = (Inches(e.x), Inches(e.y), Inches(e.w), Inches(e.h))
            if isinstance(e, Rect):
                sh = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, *box)
                sh.fill.solid()
                sh.fill.fore_color.rgb = rgb(e.fill)
                sh.line.fill.background()
                sh.shadow.inherit = False
            elif isinstance(e, Img):
                sl.shapes.add_picture(str(e.path), *box)
            else:
                tf = sl.shapes.add_textbox(*box).text_frame
                tf.word_wrap = True
                tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
                tf.vertical_anchor = {'top': MSO_ANCHOR.TOP, 'middle': MSO_ANCHOR.MIDDLE}[e.valign]
                for j, line in enumerate(e.text.split('\n')):
                    p = tf.paragraphs[0] if j == 0 else tf.add_paragraph()
                    p.alignment = {'left': PP_ALIGN.LEFT, 'right': PP_ALIGN.RIGHT, 'center': PP_ALIGN.CENTER}[e.align]
                    p.line_spacing = 1.1
                    r = p.add_run()
                    r.text = line
                    f = r.font
                    f.name, f.size, f.bold, f.italic = FONT, Pt(e.size), e.bold, e.italic
                    f.color.rgb = rgb(e.color)
    prs.save(path)


def to_html(slides, path):
    css = f"""@page {{ size: {W}in {H}in; margin: 0 }}
* {{ margin: 0; padding: 0; box-sizing: border-box }}
body {{ background: #555; font-family: {FONT}, serif }}
.s {{ position: relative; width: {W}in; height: {H}in; background: {PAPER}; overflow: hidden;
     page-break-after: always; margin: 0 auto }}
.s > * {{ position: absolute }}
.t {{ display: flex; flex-direction: column; white-space: pre-wrap; line-height: 1.18 }}
@media screen {{ .s {{ margin: 24px auto }} }}"""
    out = []
    for els in slides:
        parts = []
        for e in els:
            pos = f'left:{e.x}in;top:{e.y}in;width:{e.w}in;height:{e.h}in'
            if isinstance(e, Rect):
                parts.append(f'<div style="{pos};background:{e.fill}"></div>')
            elif isinstance(e, Img):
                parts.append(f'<img src="{e.path.relative_to(HERE)}" style="{pos}">')
            else:
                st = (f'{pos};font-size:{e.size}pt;color:{e.color};font-weight:{700 if e.bold else 400};'
                      f'font-style:{"italic" if e.italic else "normal"};text-align:{e.align};'
                      f'justify-content:{"center" if e.valign == "middle" else "flex-start"}')
                parts.append(f'<div class="t" style="{st}">{html.escape(e.text)}</div>')
        out.append('<section class="s">' + ''.join(parts) + '</section>')
    path.write_text(f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>Grup 3 · 18 Aralık</title>'
                    f'<style>{css}</style></head><body>{"".join(out)}</body></html>', encoding='utf-8')


if __name__ == '__main__':
    slides = build()
    to_pptx(slides, HERE / 'sunum_18_aralik_TR.pptx')
    to_html(slides, HERE / 'sunum_18_aralik_TR.html')
    subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer',
                    f'--print-to-pdf={HERE / "sunum_18_aralik_TR.pdf"}',
                    (HERE / 'sunum_18_aralik_TR.html').as_uri()], check=True, capture_output=True)
    print('ok', len(slides), 'slayt')
