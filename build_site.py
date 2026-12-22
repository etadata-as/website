"""Build the Etadata website in Norwegian (root) and English (en/) from one template.
Usage: python build_site.py .   (run in this folder; edit page texts here, styles in site.css)
Norwegian is the default language: etadata.no opens in Norwegian, etadata.no/en/ in English.
Rule: few words. Contact details live only in the panel and on the contact page."""
import sys, pathlib

OUT = pathlib.Path(sys.argv[1])

MARK = ('<svg viewBox="16 -6 186 168" aria-hidden="true"><path d="M28 40 V120 M28 72 C28 52 42 40 60 40 C78 40 92 52 92 72 V156" '
        'fill="none" stroke-width="18" stroke-linejoin="round"/><ellipse cx="156" cy="80" rx="32" ry="31" fill="none" stroke-width="18"/>'
        '<path d="M188 4 V120" fill="none" stroke-width="18"/></svg>')

FILES = {
    "no": {"home": "index.html", "services": "tjenester.html", "about": "om-oss.html", "contact": "kontakt.html"},
    "en": {"home": "index.html", "services": "services.html", "about": "about.html", "contact": "contact.html"},
}
DIR = {"no": "", "en": "en/"}
UP = {"no": "", "en": "../"}

T = {
    "no": dict(
        nav={"home": "Hjem", "services": "Tjenester", "about": "Om oss", "contact": "Kontakt"},
        values=["Åpen", "Oppriktig", "Robust", "Enkel", "Effektiv"],
        one_liner="Etadata gjør rådata om til klare beslutninger.",
        mission="Vi viser bedrifter hva egne data forteller, og hvordan de kan bruke det til å jobbe smartere.",
        vision="Innen 2032 å være et av Norges ledende uavhengige konsulentselskaper innen data.",
        promise="Ingen datadump. Bare klare svar, underbygget av solid analyse.",
        raw="Rådata", answer="Klart svar",
        diagram_alt="Mange spredte datapunkter som samles til ett klart svar",
        pillars=[("Innsikt", "Hva dataene sier."), ("Effektivitet", "Hvor du kan spare."),
                 ("Klarhet", "Tallene på én side."), ("Vekst", "Hvor du kan vokse.")],
        s_h1="Tjenester", s_lead="Fire steg fra rådata til en klar beslutning.",
        who_label="For", who=["Små og mellomstore bedrifter", "Energi, miljø og sirkulærøkonomi"],
        track=["Rådata", "Innsikt", "Effektivitet", "Klarhet", "Vekst", "Beslutning"],
        deliver_label="Levert som", deliver=["Rapporter", "Dashbord", "Innsiktsmøter"],
        a_h1="Om oss",
        mission_label="Misjon", vision_label="Visjon", values_label="Verdier",
        role="Daglig leder og grunnlegger",
        bio="Energiekspert med lang erfaring fra markeder og dataanalyse. Engasjert i energi, miljø, effektivitet, gjenbruk og optimalisering.",
        steps=["Vi samler dataene.", "Vi finner mønstrene.", "Vi finner besparelser.", "Alt på én side.",
               "Vi viser muligheter.", "Du bestemmer, med fakta."],
        how_label="Slik jobber vi",
        ex_label="Eksempler",
        examples=[("Eksempel · liten bedrift", "Elektrofirma, 20 ansatte", "Data: timelister, fakturaer, kjørebøker.",
                   ["Hvilke oppdrag som tjener penger, og hvilke som taper.", "Færre tomme kilometer og mindre overtid.",
                    "Én dashbordside, lest hver mandag.", "Hvilke tjenester som bør vokse."]),
                  ("Eksempel · offentlig sektor", "Kommune og klima", "Data: energiattester, bygningsregister, forbruk, grunnvannsbrønner.",
                   ["Hvilke bygg som bruker mest energi per m², og hvorfor.", "Byggene rangert etter CO₂-kutt per krone.",
                    "Ett kart og én side til det politiske møtet.", "Årlig oppfølging: virker tiltakene?"])],
        a_lead="Ingeniørpresisjon. Enkle svar.",
        skills_label="Kompetanse",
        skills=["Petroleumsteknologi", "Geologiske data og reservoardata", "Usikkerhet og Monte Carlo",
                "Energidata", "Python og AI-agenter", "Dashbord og visualisering"],
        principles=["Ingen oppdiktede tall. Hvert tall har en kilde.", "Usikkerhet vises som et spenn, ikke ett tall.",
                    "Metoden kan forklares steg for steg."], more_services="Se tjenestene", more_about="Mer om oss",
        who_line="For små og mellomstore bedrifter, og for energi, miljø og sirkulærøkonomi.",
        process_alt="Animasjon: rådata går node for node gjennom innsikt, effektivitet, klarhet og vekst til en beslutning",
        c_h1="Kontakt", c_lead="Fortell oss hva du vil bestemme.",
        tab={"services": "Tjenester", "about": "Om oss", "contact": "Kontakt"},
        desc={"home": "Etadata gjør rådata om til klare beslutninger.",
              "services": "Innsikt, effektivitet, klarhet og vekst.",
              "about": "Om Etadata: misjon, visjon og verdier.",
              "contact": "info@etadata.no, +47 968 75 193."},
    ),
    "en": dict(
        nav={"home": "Home", "services": "Services", "about": "About", "contact": "Contact"},
        values=["Open", "Sincere", "Robust", "Simple", "Efficient"],
        one_liner="Etadata turns raw data into clear decisions.",
        mission="We help companies see what their data is telling them and use it to work smarter.",
        vision="By 2032, to be one of Norway's leading independent data consultancies.",
        promise="No data dumps. Just clear answers, backed by robust analysis.",
        raw="Raw data", answer="Clear answer",
        diagram_alt="Many scattered data points converging into one clear answer",
        pillars=[("Insight", "What your data says."), ("Efficiency", "Where you can save."),
                 ("Clarity", "Your numbers on one page."), ("Growth", "Where you can grow.")],
        s_h1="Services", s_lead="Four steps from raw data to a clear decision.",
        who_label="For", who=["Small and medium-sized businesses", "Energy, environment and circular economy"],
        track=["Raw data", "Insight", "Efficiency", "Clarity", "Growth", "Decision"],
        deliver_label="Delivered as", deliver=["Reports", "Dashboards", "Insight sessions"],
        a_h1="About",
        mission_label="Mission", vision_label="Vision", values_label="Values",
        role="CEO and Founder",
        bio="Energy expert with extensive experience in markets and data analysis. Engaged in energy, environment, efficiency, reuse and optimisation.",
        steps=["We gather your data.", "We find the patterns.", "We find the savings.", "All on one page.",
               "We show where to grow.", "You decide, on facts."],
        how_label="How we work",
        ex_label="Examples",
        examples=[("Example · small business", "Electrical firm, 20 employees", "Data: timesheets, invoices, driving logs.",
                   ["Which jobs make money, and which lose it.", "Fewer empty kilometres and less overtime.",
                    "One dashboard page, read every Monday.", "Which services should grow."]),
                  ("Example · public sector", "Municipality and climate", "Data: energy certificates, building register, consumption, groundwater wells.",
                   ["Which buildings use the most energy per m², and why.", "Buildings ranked by CO₂ cut per krone.",
                    "One map and one page for the political meeting.", "Yearly follow-up: are the measures working?"])],
        a_lead="Engineering precision. Simple answers.",
        skills_label="Expertise",
        skills=["Petroleum engineering", "Geological and reservoir data", "Uncertainty and Monte Carlo",
                "Energy data", "Python and AI agents", "Dashboards and visualisation"],
        principles=["No invented numbers. Every number has a source.", "Uncertainty is shown as a range, not a single number.",
                    "The method can be explained step by step."], more_services="See our services", more_about="More about us",
        who_line="For small and medium-sized businesses, and for energy, environment and circular economy.",
        process_alt="Animation: raw data moves node by node through insight, efficiency, clarity and growth to a decision",
        c_h1="Contact", c_lead="Tell us what you want to decide.",
        tab={"services": "Services", "about": "About", "contact": "Contact"},
        desc={"home": "Etadata turns raw data into clear decisions.",
              "services": "Insight, efficiency, clarity and growth.",
              "about": "About Etadata: mission, vision and values.",
              "contact": "info@etadata.no, +47 968 75 193."},
    ),
}

LEGAL = {"no": "Etadata AS (tidligere The Nordic AI Agency AS) · Org.nr. 838 168 272 · Fredensborgveien 22G, 0177 Oslo",
         "en": "Etadata AS (formerly The Nordic AI Agency AS) · Org. no. 838 168 272 · Fredensborgveien 22G, 0177 Oslo, Norway"}
PHONE = '<a href="tel:+4796875193">+47 968 75 193</a>'
EMAIL = '<a href="mailto:info@etadata.no">info@etadata.no</a>'


def diagram(t):
    """Hero illustration, not data: chaotic raw data drifts into the ηd node (us); an orderly stream leaves it
    for the clear answer (Ember, labelled). Particles move with SMIL animateMotion; hidden for reduced motion."""
    C, R = (380, 160), 46                                    # our node
    pts = [(30, 40, 5), (70, 95, 4), (24, 150, 6), (88, 200, 4), (40, 250, 5), (120, 60, 4), (136, 140, 5),
           (110, 230, 4), (170, 30, 4), (190, 110, 4), (178, 186, 5), (60, 280, 4), (150, 270, 3.5), (210, 250, 4),
           (96, 20, 3), (226, 70, 3.5), (20, 210, 3.5)]
    starts = [(30, 40), (24, 150), (40, 250), (136, 140), (170, 30), (178, 186), (210, 250), (120, 60), (88, 200), (60, 280)]
    ins = [f"M{x} {y} C{x + 170} {y} {C[0] - 110} {C[1]} {C[0] - R} {C[1]}" for x, y in starts]
    out = f"M{C[0] + R} {C[1]} H596"
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in pts)
    lines = "".join(f'<path d="{d}"/>' for d in ins)
    parts = []
    for i, d in enumerate(ins):                              # irregular: different speeds, sizes, offsets
        for k in range(2):
            dur = 2.6 + (i * 7 % 5) * 0.45 + k * 0.6
            beg = -((i * 1.37 + k * 1.9) % dur)
            r = 2.5 + (i + k) % 3
            parts.append(f'<circle r="{r}" fill="#9DB6E8"><animateMotion dur="{dur:.2f}s" begin="{beg:.2f}s" repeatCount="indefinite" path="{d}"/>'
                         f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.15;.85;1" dur="{dur:.2f}s" begin="{beg:.2f}s" repeatCount="indefinite"/></circle>')
    for k in range(4):                                       # orderly: same size, same speed, even spacing
        parts.append(f'<circle r="4.5" fill="#0047CC"><animateMotion dur="1.6s" begin="{-k * 0.4:.1f}s" repeatCount="indefinite" path="{out}"/>'
                     f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.85;1" dur="1.6s" begin="{-k * 0.4:.1f}s" repeatCount="indefinite"/></circle>')
    mark = MARK.replace('<svg viewBox="16 -6 186 168" aria-hidden="true">',
                        f'<svg x="{C[0] - 25}" y="{C[1] - 23}" width="50" height="46" viewBox="16 -6 186 168">').replace("<path", '<path stroke="#FFFFFF"').replace("<ellipse", '<ellipse stroke="#FFFFFF"')
    return f'''      <svg class="diagram" viewBox="0 0 680 320" role="img" aria-label="{t["diagram_alt"]}">
        <g fill="none" stroke="#E1E9F8" stroke-width="1.5">{lines}</g>
        <g fill="#C9D8F5">{dots}</g>
        <path d="{out}" stroke="#C9D8F5" stroke-width="2"/>
        <g class="particles">{"".join(parts)}</g>
        <circle class="ring" cx="{C[0]}" cy="{C[1]}" r="{R}" fill="none" stroke="#0047CC" stroke-width="2"/>
        <circle class="ring late" cx="{C[0]}" cy="{C[1]}" r="{R}" fill="none" stroke="#0047CC" stroke-width="2"/>
        <circle cx="{C[0]}" cy="{C[1]}" r="{R}" fill="#0047CC"/>
        {mark}
        <circle class="ring ember" cx="616" cy="160" r="22" fill="none" stroke="#F28A1E" stroke-width="2"/>
        <circle cx="616" cy="160" r="22" fill="#F28A1E"/>
        <text x="20" y="314" class="dlabel">{t["raw"]}</text>
        <text x="616" y="214" text-anchor="middle" class="dlabel strong">{t["answer"]}</text>
      </svg>'''


def process(t):
    """Animated process: the line moves node by node from raw data to decision, and a popup explains each step.
    Illustration, not data. Keyframes are generated here so the timing stays in one place."""
    names, steps, n = t["track"], t["steps"], len(t["track"])
    P, STEP, MOVE = 12.0, 1.5, 0.4          # loop length, time per step, time the line takes to the next node (s)
    xs = [50 + i * 116 for i in range(n)]
    on = [0.3 + i * STEP for i in range(n)]
    pct = lambda sec: f"{sec / P * 100:.1f}%"
    css, segs, nodes, pops = [], [], [], []
    for i in range(n - 1):
        a, b = on[i + 1] - MOVE, on[i + 1]
        css.append(f"@keyframes pr-s{i}{{0%,{pct(a)}{{stroke-dashoffset:116}}{pct(b)},90%{{stroke-dashoffset:0}}95%,100%{{stroke-dashoffset:116}}}}")
        segs.append(f'<path class="pr-seg" style="animation-name:pr-s{i}" d="M{xs[i]} 92 H{xs[i + 1]}"/>')
    for i, (x, name, msg) in enumerate(zip(xs, names, steps)):
        last = i == n - 1
        col = "#F28A1E" if last else "#0047CC"
        a = pct(on[i] - .1)
        css.append(f"@keyframes pr-n{i}{{0%,{a}{{fill:#FFFFFF;stroke:#C9D8F5;transform:scale(1)}}"
                   f"{pct(on[i] + .12)}{{fill:{col};stroke:{col};transform:scale(1.3)}}"
                   f"{pct(on[i] + .4)},90%{{fill:{col};stroke:{col};transform:scale(1)}}"
                   f"95%,100%{{fill:#FFFFFF;stroke:#C9D8F5;transform:scale(1)}}}}")
        css.append(f"@keyframes pr-t{i}{{0%,{a}{{fill:#9DB6E8}}{pct(on[i] + .12)},90%{{fill:#0B1B3F}}95%,100%{{fill:#9DB6E8}}}}")
        off = "90%" if last else pct(on[i + 1] - MOVE)
        gone = "95%" if last else pct(on[i + 1] - MOVE + .2)
        css.append(f"@keyframes pr-p{i}{{0%,{a}{{opacity:0;transform:translateY(6px)}}{pct(on[i] + .2)},{off}{{opacity:1;transform:none}}"
                   f"{gone},100%{{opacity:0;transform:none}}}}")
        cx = min(max(x, 120), 560)
        pops.append(f'<g class="pr-pop{" end" if last else ""}" style="animation-name:pr-p{i}">'
                    f'<rect x="{cx - 120}" y="4" width="240" height="40" rx="8"/><path d="M{x - 7} 43 L{x} 51 L{x + 7} 43 Z"/>'
                    f'<text class="pr-num" x="{cx - 106}" y="29">→</text><text class="pr-msg" x="{cx - 78}" y="29">{msg}</text></g>')
        nodes.append(f'<circle class="pr-node{" end" if last else ""}" style="animation-name:pr-n{i}" cx="{x}" cy="92" r="{16 if last else 11}"/>'
                     f'<text class="pr-text{" strong" if last else ""}" style="animation-name:pr-t{i}" x="{x}" y="140" text-anchor="middle">{name}</text>')
    return f'''      <svg class="process" viewBox="0 0 680 150" role="img" aria-label="{t["process_alt"]}">
        <style>{"".join(css)}</style>
        <path d="M{xs[0]} 92 H{xs[-1]}" stroke="#E6EEFC" stroke-width="4"/>
        <g>{"".join(segs)}</g>
        {"".join(nodes)}
        {"".join(pops)}
      </svg>'''


def lang_toggle(lang, key):
    out = []
    for l in ("no", "en"):
        if l == lang:
            out.append(f'<span aria-current="true">{l.upper()}</span>')
        else:
            out.append(f'<a href="{UP[lang] + DIR[l] + FILES[l][key]}" hreflang="{l}" lang="{l}">{l.upper()}</a>')
    return '<div class="lang" aria-label="Language">' + '<span class="sep">|</span>'.join(out) + '</div>'


def page(lang, key, theme, h1, lead, main, kicker=""):
    t, f = T[lang], FILES[lang]
    nav = "\n".join(f'        <a href="{f[k]}"{" aria-current=\"page\"" if k == key else ""}>{t["nav"][k]}</a>'
                    for k in ("home", "services", "about", "contact"))
    tab = "Etadata – Efficient data." if key == "home" else f'{t["tab"][key]} – Etadata'
    alt = "en" if lang == "no" else "no"
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{tab}</title>
<meta name="description" content="{t["desc"][key]}">
<link rel="alternate" hreflang="{alt}" href="{UP[lang] + DIR[alt] + FILES[alt][key]}">
<link rel="icon" href="{UP[lang]}favicon.ico">
<link rel="stylesheet" href="{UP[lang]}site.css">
</head>
<body class="{theme}">
<div class="page">

  <aside class="panel">
    <div class="head">
      <a class="logo" href="{f["home"]}" aria-label="etadata.">{MARK}<span class="bar"></span><span class="word">etadata.</span></a>
      <nav aria-label="Main">
{nav}
      </nav>
    </div>
    <div class="intro">
      {f'<p class="kicker">{kicker}</p>' if kicker else ""}
      <h1>{h1}</h1>
      <div class="rule"></div>
      <p class="lead">{lead}</p>
    </div>
    <div class="bottom">
      <p>{EMAIL}<br>{PHONE}</p>
      <p class="legal">{LEGAL[lang]}</p>
    </div>
  </aside>

  <main class="main">
    <div class="topbar">{lang_toggle(lang, key)}</div>
{main}
  </main>

</div>
</body>
</html>
'''


def home(t, f):
    pillars = "".join(f'<a href="{f["services"]}"><i>{k:02d}</i><b>{n}</b><span>{d}</span></a>' for k, (n, d) in enumerate(t["pillars"], 1))
    deliver = "".join(f'<span class="tag">{x}</span>' for x in t["deliver"])
    vals = "".join(f"<span>{v}</span>" for v in t["values"])
    return f'''    <div class="first-screen">
      <section class="hero-diagram">
{diagram(t)}
      </section>
      <section class="pillars">{pillars}</section>
      <p class="promise">{t["promise"]}</p>
    </div>
    <section class="teaser">
      <p class="label">{t["nav"]["services"]}</p>
      <h2>{t["s_lead"]}</h2>
      <p>{t["who_line"]}</p>
      <div class="tags">{deliver}</div>
      <a class="btn" href="{f["services"]}">{t["more_services"]} <span aria-hidden="true">→</span></a>
    </section>
    <section class="teaser">
      <p class="label">{t["nav"]["about"]}</p>
      <h2>{t["mission"]}</h2>
      <p class="values big">{vals}</p>
      <a class="btn" href="{f["about"]}">{t["more_about"]} <span aria-hidden="true">→</span></a>
    </section>'''


def services(t, f):
    who = "".join(f'<span class="tag">{x}</span>' for x in t["who"])
    deliver = "".join(f'<span class="tag">{x}</span>' for x in t["deliver"])
    names = [n for n, _ in t["pillars"]]
    cards = ""
    for lab, title, data, rows in t["examples"]:
        lines = "".join(f'<li><i>{k:02d}</i><b>{n}</b><span>{r}</span></li>' for k, (n, r) in enumerate(zip(names, rows), 1))
        cards += f'''
      <article class="case"><p class="label">{lab}</p><h3>{title}</h3><p class="data">{data}</p><ul>{lines}</ul></article>'''
    return f'''    <section class="process-wrap">
{process(t)}
    </section>
    <section class="cases">{cards}
    </section>
    <section class="pair-line">
      <div><p class="label">{t["who_label"]}</p><div class="tags">{who}</div></div>
      <div><p class="label">{t["deliver_label"]}</p><div class="tags">{deliver}</div></div>
    </section>'''


def about(t, f):
    vals = "".join(f"<span>{v}</span>" for v in t["values"])
    skills = "".join(f'<span class="tag">{x}</span>' for x in t["skills"])
    prin = "".join(f"<li><i>{k:02d}</i>{x}</li>" for k, x in enumerate(t["principles"], 1))
    return f'''    <section class="founder">
      <div class="photo" aria-hidden="true">HN</div>
      <div>
        <h2>Hans Navarro</h2>
        <p class="role">{t["role"]}</p>
        <p class="tagline">{t["bio"]}</p>
      </div>
    </section>
    <section>
      <p class="label">{t["skills_label"]}</p>
      <div class="tags">{skills}</div>
    </section>
    <section>
      <p class="label">{t["how_label"]}</p>
      <ol class="principles">{prin}</ol>
    </section>
    <section class="mv small">
      <div class="box mission"><p class="label">{t["mission_label"]}</p><p>{t["mission"]}</p></div>
      <div class="box vision"><p class="label">{t["vision_label"]}</p><p>{t["vision"]}</p></div>
    </section>
    <p class="values">{vals}</p>'''


def contact(t, f):
    return f'''    <section class="contact-big">
      <a class="mail" href="mailto:info@etadata.no">info@etadata.no</a>
      <a class="mail phone" href="tel:+4796875193">+47 968 75 193</a>
    </section>'''


for lang in ("no", "en"):
    t, f = T[lang], FILES[lang]
    pages = {
        "home": page(lang, "home", "t-royal", "Efficient data.", t["one_liner"], home(t, f)),
        "services": page(lang, "services", "t-ink", t["s_h1"], t["s_lead"], services(t, f)),
        "about": page(lang, "about", "t-ice", t["a_h1"], t["a_lead"], about(t, f)),
        "contact": page(lang, "contact", "t-royal", t["c_h1"], t["c_lead"], contact(t, f)),
    }
    folder = OUT / DIR[lang]
    folder.mkdir(exist_ok=True)
    for key, html in pages.items():
        (folder / f[key]).write_text(html, encoding="utf-8")
        print("wrote", DIR[lang] + f[key])
