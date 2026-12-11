"""Génère le HTML imprimable des fiches offres (src/guides_html/fiche-*.html)."""
import make_guides as G
from fiches_data import FICHES, PRESENTATION, FREDERIC, AVANTAGE
e = G.e
CSS = G.CSS + """
.fcover{background:#0f2d54;color:#fff;margin:0 0 6mm;padding:12mm 14mm;border-radius:3mm;display:flex;gap:8mm;align-items:center}
.fcover img{width:26mm;background:#fff;border-radius:2mm;padding:1.5mm}
.fcover .k{color:#ecd378;font-weight:800;font-size:8.5pt;letter-spacing:.08em;text-transform:uppercase;margin:0}
.fcover h1{margin:1mm 0;font-size:22pt}.fcover p.a{margin:0;color:#e0e9f7;font-size:11pt}
.adv{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:3mm 0 5mm}.adv div{border:1px solid #d5dfeb;border-top:3px solid #d4af37;border-radius:2mm;padding:3mm}
.adv strong{display:block;color:#0f2d54;font-size:10pt;margin-bottom:1mm}.adv span{font-size:9.3pt}
.frein{background:#fbf6e4;border-left:4px solid #d4af37;padding:4mm 5mm;margin:4mm 0;font-size:10.3pt;page-break-inside:avoid}
.coord{display:grid;grid-template-columns:1fr 1fr;gap:2mm 6mm;font-size:10pt}
p{text-align:justify}
"""
ORIGINE = {"audit-flash": "/audit-flash/", "audit-approfondi": "/audit-approfondi/", "formation-ia": "/formations/",
           "accompagnement-ia": "/parcours-adoption/", "referent-ia": "/referent-ia/", "conferences": "/conferences/"}
for slug, f in FICHES.items():
    lignes = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in f["lignes"])
    adv = "".join(f"<div><strong>{e(t)}</strong><span>{e(d)}</span></div>" for t, d in AVANTAGE)
    doc = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Fiche {e(f['titre'])} · Mind Impact</title><style>{CSS}@page:first{{margin:16mm 16mm 18mm}}</style></head><body>
<div class="fcover"><img src="data:image/webp;base64,{G.logo}" alt="Mind Impact"><div><p class="k">Fiche offre · L’IA qui transforme le travail</p><h1>{e(f['titre'])}</h1><p class="a">{e(f['accroche'])}</p></div></div>
<h2>Mind Impact en quelques mots</h2><p>{e(PRESENTATION)}</p>
<h2>Pour qui ?</h2><p>{e(f['pour_qui'])}</p>
<h2>L’offre en détail</h2><div class="task" style="border-top-color:#d4af37"><dl>{lignes}</dl></div>
<h2>Qui vous accompagne</h2><p>{e(FREDERIC)}</p>
<h2>L’avantage Mind Impact</h2><div class="adv">{adv}</div>
<div class="frein"><strong>La question que l’on nous pose le plus souvent.</strong> {e(f['frein'])}</div>
<div class="cta"><h2>Parlons de votre projet</h2><p><strong>Être rappelé dans la journée</strong> (jours ouvrés) : mindimpact.fr/rappel</p>
<div class="coord"><p>Frédéric Zammit, fondateur</p><p>06 20 56 42 12</p><p>frederic@mindimpact.fr</p><p>mindimpact.fr{ORIGINE[slug]}</p></div>
<p>Mind Impact SASU · 19 rue Hector Berlioz, 95430 Butry-sur-Oise · Interventions en Île-de-France et partout en France, sur place ou à distance.</p></div>
<p class="legal">Déclaration d’activité n° 11950875095 auprès du préfet de région d’Île-de-France (cet enregistrement ne vaut pas agrément de l’État). TVA non applicable, art. 293 B du CGI. Fiche mise à jour en décembre 2026.</p>
</body></html>"""
    (G.OUT / f"fiche-{slug}.html").write_text(doc, encoding="utf-8")
print("fiches HTML :", ", ".join(FICHES))
