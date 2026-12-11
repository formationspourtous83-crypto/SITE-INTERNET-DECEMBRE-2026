"""Génère le HTML imprimable des guides (src/guides_html/*.html).
Les PDF sont ensuite produits par src/guides_pdf.js (Chromium) dans site/guides/."""
import base64, html
from pathlib import Path
from guides_data import GUIDES, COMMUN_DONNEES, MESURE

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src/guides_html"
OUT.mkdir(exist_ok=True)
logo = base64.b64encode((ROOT / "site/assets/logo.webp").read_bytes()).decode()
font = base64.b64encode((ROOT / "site/assets/montserrat.woff2").read_bytes()).decode()
e = html.escape

CSS = f"""
@font-face{{font-family:M;src:url(data:font/woff2;base64,{font}) format('woff2');font-weight:100 900}}
@page{{size:A4;margin:16mm 16mm 18mm}}@page:first{{margin:0}}
*{{box-sizing:border-box}}body{{font-family:M,Arial,sans-serif;color:#18263a;font-size:10.5pt;line-height:1.5;margin:0}}
.cover{{height:296mm;width:210mm;background:#0f2d54;color:#fff;padding:26mm 22mm;display:flex;flex-direction:column;justify-content:space-between;page-break-after:always;margin:0;overflow:hidden}}
.cover img{{width:34mm;background:#fff;border-radius:3mm;padding:2mm}}
.cover .kicker{{color:#ecd378;font-weight:800;letter-spacing:.08em;text-transform:uppercase;font-size:9pt}}
.cover h1{{font-size:28pt;line-height:1.12;margin:6mm 0}}.cover .pub{{color:#e0e9f7;font-size:12pt}}
.cover .foot{{border-top:1px solid #6383ad;padding-top:5mm;color:#cfdbec;font-size:9pt}}
h2{{break-after:avoid;page-break-after:avoid;color:#0f2d54;font-size:15pt;margin:0 0 3mm;border-left:4px solid #d4af37;padding-left:3mm}}
.intro{{font-size:11pt;margin-bottom:6mm}}
.task{{border:1px solid #d5dfeb;border-top:3px solid #1a508e;border-radius:2mm;padding:3.5mm 4.5mm;margin:0 0 4mm;page-break-inside:avoid}}
.task h3{{margin:0 0 1.5mm;font-size:11.5pt;color:#0f2d54}}.task h3 span{{color:#d4af37;margin-right:2mm}}
.task dl{{margin:0;display:grid;grid-template-columns:32mm 1fr;gap:1mm 3mm}}.task dt{{font-weight:750;color:#1a508e;font-size:9pt}}.task dd{{margin:0;font-size:9.8pt}}
.box{{background:#f3f6fa;border-left:4px solid #d4af37;padding:4mm 5mm;margin:5mm 0;page-break-inside:avoid}}
.box ul{{margin:2mm 0 0;padding-left:5mm}}
.cta{{background:#0f2d54;color:#fff;border-radius:2mm;padding:6mm;margin-top:6mm;page-break-inside:avoid}}
.cta h2{{color:#f0d67e;border:0;padding:0}}.cta p{{color:#e0e9f7;margin:2mm 0}}.cta strong{{color:#fff}}
.legal{{font-size:8pt;color:#5d6b7e;margin-top:5mm}}
"""

for slug, g in GUIDES.items():
    tasks = "".join(
        f'<div class="task"><h3><span>{i:02d}</span>{e(t)}</h3><dl><dt>La situation</dt><dd>{e(sit)}</dd>'
        f'<dt>Ce que fait l’IA</dt><dd>{e(ia)}</dd><dt>Ce que vous y gagnez</dt><dd>{e(gain)}</dd>'
        f'<dt>La précaution</dt><dd>{e(prec)}</dd></dl></div>'
        for i, (t, sit, ia, gain, prec) in enumerate(g["taches"], 1))
    donnees = "".join(f"<li>{e(x)}</li>" for x in COMMUN_DONNEES)
    doc = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{e(g['titre'])}</title><style>{CSS}</style></head><body>
<section class="cover"><div><img src="data:image/webp;base64,{logo}" alt="Mind Impact"><p class="kicker" style="margin-top:14mm">Guide gratuit · Mind Impact</p>
<h1>{e(g['titre'])}</h1><p class="pub">{e(g['public'])}</p></div>
<div class="foot">L’IA qui transforme le travail · mindimpact.fr<br>Frédéric Zammit · 1 350 personnes formées à l’IA</div></section>
<h2>Pourquoi ce guide</h2><p class="intro">{e(g['intro'])}</p>
<div class="box"><strong>Comment lire chaque fiche.</strong> Les gains décrits sont des gains potentiels : ils dépendent de vos tâches, de vos outils et de la façon dont l’équipe s’approprie l’usage. {e(MESURE)}</div>
<h2>Les 10 usages</h2>{tasks}
<h2>Protéger vos données : les 5 règles</h2><div class="box"><ul>{donnees}</ul></div>
<h2>Votre première action dès demain</h2><div class="box">{e(g['action'])}</div>
<div class="cta"><h2>Et pour aller plus loin ?</h2><p>Un outil ne change pas une habitude. Ce qui fait la différence, c’est l’accompagnement des équipes après la formation, sur leurs propres cas, jusqu’à ce que la pratique tienne.</p>
<p><strong>Audit Flash offert :</strong> 30 minutes pour parler de votre projet, puis un compte rendu personnalisé d’une page sous 48 heures, que vous travailliez avec nous ou non.</p>
<p><strong>Être rappelé dans la journée :</strong> mindimpact.fr/rappel · frederic@mindimpact.fr</p></div>
<p class="legal">© Mind Impact, 2026. Ce guide présente des usages généraux et ne constitue ni un conseil juridique ni un conseil financier. Vérifiez toujours les règles applicables à votre activité.</p>
</body></html>"""
    (OUT / f"{slug}.html").write_text(doc, encoding="utf-8")
print("guides HTML :", ", ".join(GUIDES))
