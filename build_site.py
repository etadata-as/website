"""Build the Etadata website in Norwegian (root) and English (en/) from one template.
Usage: python build_site.py .   (run in this folder; edit page texts here, styles in site.css)
Norwegian is the default language: etadata.no opens in Norwegian, etadata.no/en/ in English.
Rule: few words. Contact details live in the panel (computer), in the footer (tablet) and on the contact page (all).
One set of pages, three layouts, chosen by the browser from the screen width (see site.css):
phone under 700 px, tablet 700-1023 px, computer from 1024 px.
wide("...") marks words that a phone leaves out."""
import hashlib
import random, sys, pathlib

OUT = pathlib.Path(sys.argv[1])

MARK = ('<svg viewBox="16 -6 186 168" aria-hidden="true"><path d="M28 40 V120 M28 72 C28 52 42 40 60 40 C78 40 92 52 92 72 V156" '
        'fill="none" stroke-width="18" stroke-linejoin="round"/><ellipse cx="156" cy="80" rx="32" ry="31" fill="none" stroke-width="18"/>'
        '<path d="M188 4 V120" fill="none" stroke-width="18"/></svg>')

ICONS = {  # shown in the phone menu only
    "home": '<path d="M4 11.2 12 4.500l8 6.700V19a1 1 0 0 1-1 1h-4.600v-5.400H9.600V20H5a1 1 0 0 1-1-1z"/>',
    "services": '<path d="M6 6l6 6M6 18l6-6h6"/><circle cx="5" cy="5" r="2"/><circle cx="5" cy="19" r="2"/><circle cx="19.500" cy="12" r="2"/>',
    "about": '<circle cx="12" cy="8.200" r="3.700"/><path d="M4.500 20c.7-4 3.700-6 7.500-6s6.800 2 7.500 6"/>',
    "contact": '<rect x="3.500" y="5.500" width="17" height="13" rx="2"/><path d="m4 7 8 6 8-6"/>',
}

wide = lambda text: f'<span class="wide">{text}</span>'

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
        promise="Ingen datadump. <br>Bare klare svar" + wide(", underbygget av solid analyse") + ".",
        raw="Rådata", answer="Klart svar",
        diagram_alt="Mange spredte datapunkter som samles til ett klart svar",
        pillars=[("Innsikt", "Hva dataene sier."), ("Effektivitet", "Hvor du kan spare."),
                 ("Klarhet", "Tallene på én side."), ("Vekst", "Hvor du kan vokse.")],
        s_h1="Tjenester", s_lead="Fire steg fra rådata til en klar beslutning.",
        track=["Rådata", "Innsikt", "Effektivitet", "Klarhet", "Vekst", "Beslutning"],
        deliver=["Rapporter", "Dashbord", "Innsiktsmøter"],
        a_h1="Om oss",
        mission_label="Misjon", vision_label="Visjon", values_label="Verdier",
        role="Daglig leder og grunnlegger",
        bio="Energiekspert med lang erfaring fra markeder og dataanalyse." + wide(" Engasjert i energi, miljø, effektivitet, gjenbruk og optimalisering."),
        steps=["Vi finner mønstrene.", "Vi ser hva som kan bli bedre.", "Alt på én side.",
               "Vi viser muligheter.", "Du bestemmer, med fakta."],
        how_label="Slik jobber vi",
        prod_label="Tre måter å jobbe med oss på", ex_label="Eksempel",
        products=[("Rask analyse", "Ett spørsmål, ett datasett, ett klart svar. Fast pris.",
                   "Bakeri", "Hva bør vi bake mer av, og når?"),
                  ("Full analyse", "Mer data, samlet og forklart. For bedrifter med flere systemer og større beslutninger. Fast pris.",
                   "Elektrofirma, 20 ansatte", "Hvilke oppdrag tjener vi på, og hvilke taper vi på?"),
                  ("Skreddersydd prosjekt", "Når spørsmålet krever sin egen metode. Vi bygger analysen rundt det. For energi, effektivitet og miljø.",
                   "Energitiltak", "Virker tiltakene så godt som planlagt?")],
        format_line="Du får svaret som rapport, presentasjon eller møte. Du velger.",
        a_lead="Ingeniørpresisjon. Enkle svar.",
        skills=["Energi", "Dataanalyse", "AI-agenter"],
        chat=["Vi har masse data, men ingen oversikt.", "Send det du har. Rot er helt greit.", "Hva vil du bestemme?",
              "Hvor vi kan spare.", "Her. Alt på én side, med kilder."],
        more_services="Se tjenestene", more_about="Mer om oss",
        who_line="For små og mellomstore bedrifter, og for energi, miljø og sirkulærøkonomi.",
        write="Send e-post", call="Ring oss", contact_us="Kontakt oss",
        c_h1="Kontakt", c_lead="Fortell oss hva du vil bestemme.",
        tab={"services": "Tjenester", "about": "Om oss", "contact": "Kontakt"},
        desc={"home": "Etadata gjør rådata om til klare beslutninger.",
              "services": "Innsikt, effektivitet, klarhet og vekst.",
              "about": "Om Etadata: misjon, visjon og verdier.",
              "contact": "info@etadata.no, +47 968 75 193."},
    ),
    "en": dict(
        nav={"home": "Home", "services": "Services", "about": "About us", "contact": "Contact"},
        values=["Open", "Sincere", "Robust", "Simple", "Efficient"],
        one_liner="Etadata turns raw data into clear decisions.",
        mission="We help companies see what their data is telling them and use it to work smarter.",
        vision="By 2032, to be one of Norway's leading independent data consultancies.",
        promise="No data dumps. <br>Just clear answers" + wide(", backed by robust analysis") + ".",
        raw="Raw data", answer="Clear answer",
        diagram_alt="Many scattered data points converging into one clear answer",
        pillars=[("Insight", "What your data says."), ("Efficiency", "Where you can save."),
                 ("Clarity", "Your numbers on one page."), ("Growth", "Where you can grow.")],
        s_h1="Services", s_lead="Four steps from raw data to a clear decision.",
        track=["Raw data", "Insight", "Efficiency", "Clarity", "Growth", "Decision"],
        deliver=["Reports", "Dashboards", "Insight sessions"],
        a_h1="About us",
        mission_label="Mission", vision_label="Vision", values_label="Values",
        role="CEO and Founder",
        bio="Energy expert with extensive experience in markets and data analysis." + wide(" Engaged in energy, environment, efficiency, reuse and optimisation."),
        steps=["We find the patterns.", "We see what can be improved.", "All on one page.",
               "We show where to grow.", "You decide, on facts."],
        how_label="How we work",
        prod_label="Three ways to work with us", ex_label="Example",
        products=[("Quick analysis", "One question, one set of data, one clear answer. Fixed price.",
                   "Bakery", "What should we bake more of, and when?"),
                  ("Full analysis", "More data, combined and explained. For businesses with several systems and bigger decisions. Fixed price.",
                   "Electrical firm, 20 employees", "Which jobs make money, and which lose it?"),
                  ("Custom project", "When your question needs its own method. We build the analysis around it. For energy, efficiency and environment.",
                   "Energy measures", "Do our measures work as well as planned?")],
        format_line="You get the answer as a report, a presentation or a meeting. You choose.",
        a_lead="Engineering precision. Simple answers.",
        skills=["Energy", "Data analysis", "AI agents"],
        chat=["We have lots of data, but no overview.", "Send what you have. Messy is fine.", "What do you want to decide?",
              "Where we can save.", "Here. All on one page, with sources."],
        more_services="See our services", more_about="More about us",
        who_line="For small and medium-sized businesses, and for energy, environment and circular economy.",
        write="Send an email", call="Call us", contact_us="Contact us",
        c_h1="Contact", c_lead="Tell us what you want to decide.",
        tab={"services": "Services", "about": "About us", "contact": "Contact"},
        desc={"home": "Etadata turns raw data into clear decisions.",
              "services": "Insight, efficiency, clarity and growth.",
              "about": "About Etadata: mission, vision and values.",
              "contact": "info@etadata.no, +47 968 75 193."},
    ),
}

LEGAL = {"no": "Etadata AS (tidligere The Nordic AI Agency AS) · Org.nr.&nbsp;838&nbsp;168&nbsp;272 · Fredensborgveien&nbsp;22G, 0177&nbsp;Oslo",
         "en": "Etadata AS (formerly The Nordic AI Agency AS) · Org.&nbsp;no.&nbsp;838&nbsp;168&nbsp;272 · Fredensborgveien&nbsp;22G, 0177&nbsp;Oslo, Norway"}
PHONE = '<a href="tel:+4796875193">+47 968 75 193</a>'
EMAIL = '<a href="mailto:info@etadata.no">info@etadata.no</a>'


def stamp(name):
    """Short code that changes when the file does, so browsers never mix a new page with an old saved style file."""
    return hashlib.md5((OUT / name).read_bytes()).hexdigest()[:8]


def diagram(t):
    """Hero illustration, not data: scattered raw data runs along straight lines into the ηd node (us); an orderly
    stream leaves it for the clear answer. The intro animation lands on #node, so keep that id."""
    X, Y, R, END = 292, 112, 42, 452
    pts = [(14, 34, 5), (66, 12, 3.5), (128, 26, 4.5), (190, 14, 3), (36, 72, 3.5), (100, 62, 5), (164, 58, 3.5),
           (8, 112, 4), (74, 106, 3.5), (142, 98, 4.5), (40, 146, 5), (112, 142, 3.5), (172, 150, 4), (14, 188, 3.5),
           (78, 184, 5), (140, 190, 4), (200, 196, 3)]
    lines = "".join(f'<path d="M{x} {y}L{X} {Y}"/>' for x, y, _ in pts)
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in pts)
    moving = "".join(f'<circle class="go" style="--x:{X - x}px;--y:{Y - y}px;--d:-{i * .37 % 3.4:.2f}s" cx="{x}" cy="{y}" r="2.8"/>'
                     for i, (x, y, _) in enumerate(pts))
    moving += "".join(f'<circle class="go out" style="--x:{END - X}px;--y:0px;--d:-{i * .6:.1f}s" cx="{X}" cy="{Y}" r="3.8"/>' for i in range(4))
    mark = MARK.replace('<svg viewBox="16 -6 186 168" aria-hidden="true">',
                        f'<svg x="{X - 24}" y="{Y - 20.5}" width="48" height="41" viewBox="19 4 178 152" stroke="#fff">')
    return f"""      <figure class="hero-diagram">
        <svg viewBox="0 0 480 224" role="img" aria-label="{t["diagram_alt"]}">
          <g stroke="#C9D9F6" stroke-width="1.4">{lines}</g>
          <path d="M{X} {Y}H{END}" stroke="#8FB0EA" stroke-width="2"/>
          <g fill="#A9C2F0">{dots}</g>
          <g fill="#0047CC">{moving}</g>
          <circle cx="{X}" cy="{Y}" r="{R + 9}" fill="#fff" stroke="#D6E2F8" stroke-width="2.5"/>
          <circle id="node" cx="{X}" cy="{Y}" r="{R}" fill="#0047CC"/>
          {mark}
          <circle cx="{END}" cy="{Y}" r="19" fill="#F28A1E"/>
        </svg>
        <figcaption><span>{t["raw"]}</span><b>{t["answer"]}</b></figcaption>
      </figure>"""


def process(t):
    """Four steps from raw data to a decision. Only the real steps are numbered: raw data is where it starts and the
    decision is where it ends. Twelve dots leave the chaos and are put in better order step by step; every picture
    starts where the one before it ended. site.js plays it, one step at a time."""
    rnd = random.Random(4)

    def scatter(n, w, h, gap):                     # chaotic, but never on top of each other
        found = []
        while len(found) < n:
            x, y = rnd.uniform(9, w - 9), rnd.uniform(9, h - 9)
            if all((x - a) ** 2 + (y - b) ** 2 > gap ** 2 for a, b in found):
                found.append((x, y))
        return found

    def raw(cls, w, h, n):
        dots = "".join(f'<circle style="--d:-{i * .6 % 4:.1f}s;--x:{i * 7 % 9 - 4}px;--y:{i * 5 % 9 - 4}px" cx="{x:.0f}" cy="{y:.0f}" r="{[3, 4.6, 3.6, 5.2][i % 4]}"/>'
                       for i, (x, y) in enumerate(scatter(n, w, h, 16)))
        return f'<svg class="{cls} drift" viewBox="0 0 {w} {h}" aria-hidden="true">{dots}</svg>'

    chaos = [(24, 30), (66, 60), (20, 56), (44, 70), (12, 14), (54, 14), (74, 30), (80, 58), (34, 78), (58, 80), (38, 44), (72, 76)]
    pattern = [(16, 68), (34, 52), (50, 58), (70, 24), (20, 20), (42, 24), (58, 38), (74, 50), (30, 74), (62, 74), (14, 42), (78, 72)]
    grid = [(20 + 16 * c, 28 + 16 * y) for y in range(3) for c in range(4)]
    bars = [(20 + 16 * c, 68 - 14 * k) for c, n in enumerate((1, 2, 4, 5)) for k in range(n)]
    states = [[(x, y, True) for x, y in chaos], [(x, y, i < 4) for i, (x, y) in enumerate(pattern)],
              [(x, y, i % 4 < 2) for i, (x, y) in enumerate(grid)], [(x, y, True) for x, y in grid],
              [(x, y, True) for x, y in bars], [(44, 44, True)] * 12]

    def picture(k):                                # 1-4 are the steps, 5 is the decision
        dots = "".join(f'<circle class="{"hot" if on else "dim"}{"" if was else " was"}" style="--x:{a - x}px;--y:{b - y}px;--w:{i * 28}ms" cx="{x}" cy="{y}" r="4.6"/>'
                       for i, ((a, b, was), (x, y, on)) in enumerate(zip(states[k - 1], states[k])))
        line = '<path class="link" pathLength="1" d="M16 68L34 52L50 58L70 24"/>' if k == 1 else ""
        big = '<circle class="big" cx="44" cy="44" r="21"/>' if k == 5 else ""
        return f'<div class="pic"><svg viewBox="0 0 88 88" aria-hidden="true">{line}{dots}{big}</svg></div>'

    names = t["track"]
    out = f'<li class="raw"><div class="pic">{raw("tall", 351, 96, 46)}{raw("square", 88, 88, 16)}</div><div><h2>{names[0]}</h2></div></li>'
    for k, (n, d) in enumerate(zip(names[1:], t["steps"]), 1):
        last = k == 5
        out += f'\n      <li{" class=\"end\"" if last else ""}>{picture(k)}<div><h2>{"" if last else f"<b>{k}</b> "}{n}</h2><p>{d}</p></div></li>'
    return f'    <ol class="steps">{out}\n    </ol>'


def lang_toggle(lang, key):
    out = []
    for l in ("no", "en"):
        if l == lang:
            out.append(f'<span aria-current="true">{l.upper()}</span>')
        else:
            out.append(f'<a href="{UP[lang] + DIR[l] + FILES[l][key]}" hreflang="{l}" lang="{l}">{l.upper()}</a>')
    return '<div class="lang" role="group" aria-label="Language">' + "".join(out) + '</div>'


def page(lang, key, h1, lead, main):
    t, f = T[lang], FILES[lang]
    nav = "\n".join(f'        <a href="{f[k]}"{" aria-current=\"page\"" if k == key else ""}><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[k]}</svg>{t["nav"][k]}</a>'
                    for k in ("home", "services", "about", "contact"))
    tab = "Etadata – Efficient data." if key == "home" else f'{t["tab"][key]} – Etadata'
    alt = "en" if lang == "no" else "no"
    up = UP[lang]
    first = f"""
<script>/* first visit: hide the page until intro.js has drawn its first frame (and never for more than 3 s) */
(function(d){{if(matchMedia("(prefers-reduced-motion:reduce)").matches)return;try{{if(location.hash!=="#intro"&&localStorage.getItem("etadata-intro"))return}}catch(e){{return}}
d.classList.add("intro");setTimeout(function(){{if(!window.etadataIntro)d.classList.remove("intro")}},3000)}})(document.documentElement)</script>
<script src="{up}intro.js?v={stamp("intro.js")}" defer></script>""" if key == "home" else ""
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{tab}</title>
<meta name="description" content="{t["desc"][key]}">
<link rel="alternate" hreflang="{alt}" href="{UP[lang] + DIR[alt] + FILES[alt][key]}">
<link rel="icon" href="{UP[lang]}favicon.ico">
<meta name="theme-color" content="#0A57E6">
<link rel="stylesheet" href="{up}site.css?v={stamp("site.css")}">
<script src="{up}site.js?v={stamp("site.js")}" defer></script>{first}
</head>
<body class="{key}">
<div class="page">

  <aside class="panel">
    <div class="head">
      <a class="logo" href="{f["home"]}" aria-label="etadata.">{MARK}<span class="bar"></span><span class="word">etadata.</span></a>
      <nav aria-label="Main">
{nav}
      </nav>
    </div>
    <div class="intro-text">
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
    </div>
    <div class="bottom">
      <p>{EMAIL}<br>{PHONE}</p>
      <p class="legal">{LEGAL[lang]}</p>
    </div>
  </aside>

  <main class="main">
{main}
  </main>

  {lang_toggle(lang, key)}

  <footer class="foot">
    <p class="reach">{EMAIL} {PHONE}</p>
    <p class="legal">{LEGAL[lang]}</p>
  </footer>

</div>
</body>
</html>
'''


def home(t, f):
    pillars = "".join(f'<a href="{f["services"]}"><h2>{n}</h2><p>{d}</p></a>' for n, d in t["pillars"])
    deliver = "".join(f"<li>{x}</li>" for x in t["deliver"])
    vals = "".join(f"<li>{v}</li>" for v in t["values"])
    return f"""    <div class="first-screen">
{diagram(t)}
      <div class="pillars">{pillars}</div>
      <p class="promise">{t["promise"]}</p>
      <a class="btn phone-only" href="{f["services"]}">{t["more_services"]} <span aria-hidden="true">→</span></a>
    </div>
    <div class="teasers">
      <section>
        <h2>{t["s_lead"]}</h2>
        <p>{t["who_line"]}</p>
        <ul class="tags">{deliver}</ul>
        <a class="btn" href="{f["services"]}">{t["more_services"]} <span aria-hidden="true">→</span></a>
      </section>
      <section>
        <h2>{t["mission"]}</h2>
        <ul class="values">{vals}</ul>
        <a class="btn" href="{f["about"]}">{t["more_about"]} <span aria-hidden="true">→</span></a>
      </section>
    </div>"""


def product_pictures():
    """One small picture per product, in the language of the steps: blue is data, orange is the answer."""
    sheet = lambda x, y: f'<rect class="sheet" x="{x}" y="{y}" width="26" height="32" rx="4"/><path class="rows" d="M{x + 6} {y + 10}h14M{x + 6} {y + 16}h14M{x + 6} {y + 22}h9"/>'
    pics = [
        sheet(14, 32) + '<path class="line" d="M40 48H68"/><circle class="answer" cx="77" cy="48" r="9"/>',
        sheet(6, 0) + sheet(6, 32) + sheet(6, 64) + '<path class="line" d="M32 16L68 48M32 48H68M32 80L68 48"/><circle class="answer" cx="77" cy="48" r="9"/>',
        # on paper (outline) against measured (filled)
        '<path class="paper" d="M14 82V22H38V82"/><path class="paper" d="M54 82V34H78V82"/><rect class="real" x="19" y="40" width="14" height="42"/>'
        '<rect class="real" x="59" y="34" width="14" height="48"/><path class="line" d="M6 82H86"/><rect class="answer" x="19" y="27" width="14" height="13"/>',
    ]
    return [f'<svg viewBox="0 0 92 96" aria-hidden="true">{p}</svg>' for p in pics]


def services(t, f):
    cards = "".join(f"""
        <li><div class="pic">{pic}</div><div><h3>{name}</h3><p>{text}</p></div>
          <div class="eg"><p class="kind">{t["ex_label"]} · {who}</p><p class="ask">{ask}</p></div></li>"""
                    for pic, (name, text, who, ask) in zip(product_pictures(), t["products"]))
    return f"""{process(t)}
    <section class="offer">
      <h2 class="label">{t["prod_label"]}</h2>
      <ul class="products">{cards}
      </ul>
      <p class="format">{t["format_line"]}</p>
    </section>
    <section class="next">
      <h2>{t["c_lead"]}</h2>
      <a class="btn" href="{f["contact"]}">{t["contact_us"]} <span aria-hidden="true">→</span></a>
    </section>"""


def conversation(t):
    """How we work, as a short chat. The client sends messy data; it is put in rows, then points to the answer.
    site.js plays it. Without it, everything is simply shown."""
    ask, send, decide, save, here = t["chat"]
    me = f'<i class="me" aria-hidden="true">{MARK}</i>'
    typing = '<span class="typing" aria-hidden="true"><s></s><s></s><s></s></span>'
    chart = '<svg viewBox="0 0 200 84" aria-hidden="true">' + "".join(
        f'<rect{" class=\"hit\"" if i == 4 else ""} style="--i:{i}" x="{6 + i * 28}" y="{78 - h}" width="18" height="{h}" rx="4"/>'
        for i, h in enumerate((30, 38, 34, 42, 70, 36, 28))) + "</svg>"
    return f"""<ol class="chat">
        <li class="client"><p>{ask}</p></li>
        <li class="us">{me}<div>{typing}<p>{send}</p></div></li>
        <li class="client data"><canvas aria-hidden="true"></canvas></li>
        <li class="us">{me}<div>{typing}<p>{decide}</p></div></li>
        <li class="client"><p>{save}</p></li>
        <li class="us">{me}<div>{typing}{chart}<p>{here}</p></div></li>
      </ol>"""


def about(t, f):
    vals = "".join(f"<li>{v}</li>" for v in t["values"])
    skills = "".join(f"<li>{x}</li>" for x in t["skills"])
    return f"""    <section>
      <h2 class="label">{t["how_label"]}</h2>
      {conversation(t)}
    </section>
    <section class="founder">
      <div class="photo" aria-hidden="true">HN</div>
      <div><h2>Hans Navarro</h2><p class="role">{t["role"]}</p></div>
      <p class="bio">{t["bio"]}</p>
      <ul class="tags">{skills}</ul>
    </section>
    <div class="pair mv">
      <section class="mission"><h2 class="label">{t["mission_label"]}</h2><p>{t["mission"]}</p></section>
      <section><h2 class="label">{t["vision_label"]}</h2><p>{t["vision"]}</p></section>
    </div>
    <ul class="values">{vals}</ul>"""


def contact(t, f):
    # the whole card is the button: it opens the e-mail program or the phone
    card = lambda link, icon, does: link.replace(">", f'><svg viewBox="0 0 24 24" aria-hidden="true">{icon}</svg><span><small>{does}</small> ', 1).replace("</a>", '</span><i aria-hidden="true">→</i></a>')
    phone = '<path d="M6.500 3.500h3l1.500 4-2 1.500a11 11 0 0 0 6 6l1.500-2 4 1.500v3a2 2 0 0 1-2.200 2A16.500 16.500 0 0 1 4.500 5.700a2 2 0 0 1 2-2.200z"/>'
    return f"""    <div class="big-links">{card(EMAIL, ICONS["contact"], t["write"])}{card(PHONE, phone, t["call"])}</div>"""


for lang in ("no", "en"):
    t, f = T[lang], FILES[lang]
    pages = {
        "home": page(lang, "home", "Efficient data.", t["one_liner"], home(t, f)),
        "services": page(lang, "services", t["s_h1"], t["s_lead"], services(t, f)),
        "about": page(lang, "about", t["a_h1"], t["a_lead"], about(t, f)),
        "contact": page(lang, "contact", t["c_h1"], t["c_lead"], contact(t, f)),
    }
    folder = OUT / DIR[lang]
    folder.mkdir(exist_ok=True)
    for key, html in pages.items():
        (folder / f[key]).write_text(html, encoding="utf-8")
        print("wrote", DIR[lang] + f[key])
