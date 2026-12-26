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

# The logo lockup as one drawing: monogram, bar and wordmark stand on the same baseline (y = 120). Do not split it up.
LOCKUP = ('<svg viewBox="19 -2 866.3 160" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="18" stroke-linejoin="round">'
          '<path d="M28 40V120M28 72C28 52 42 40 60 40C78 40 92 52 92 72V156M188 4V120"/><ellipse cx="156" cy="80" rx="32" ry="31"/>'
          '<path d="M267 4V120" stroke-width="6" opacity=".45"/></g>'
          '<path fill="currentColor" d="M381.64 122.08Q370.3 122.08 361.74 117.16Q353.17 112.24 348.35 103.52Q343.54 94.81 343.54 83.44Q343.54 71.19 348.26 62.16Q352.98 53.13 361.35 48.16Q369.72 43.19 380.72 43.19Q392.31 43.19 400.44 48.61Q408.57 54.03 412.53 63.92Q416.5 73.82 415.52 87.29H398.97V81.2Q398.9 69 394.67 63.38Q390.45 57.77 381.41 57.77Q371.18 57.77 366.18 64.11Q361.18 70.45 361.18 82.63Q361.18 94 366.18 100.23Q371.18 106.46 380.72 106.46Q386.88 106.46 391.33 103.72Q395.78 100.97 398.2 95.8L414.7 100.76Q410.42 110.89 401.44 116.48Q392.46 122.08 381.64 122.08ZM355.92 87.29V74.67H407.36V87.29ZM472.04 120Q464.65 121.42 457.54 121.22Q450.43 121.03 444.84 118.59Q439.25 116.16 436.36 110.82Q433.77 105.94 433.62 100.9Q433.47 95.86 433.47 89.46V24.5H450.13V88.54Q450.13 92.98 450.23 96.39Q450.33 99.79 451.65 101.96Q454.14 106.08 459.6 106.56Q465.05 107.04 472.04 106.04ZM419.93 58.34V45.26H472.04V58.34ZM506.32 122.08Q498.17 122.08 492.58 119Q486.98 115.93 484.11 110.8Q481.24 105.68 481.24 99.52Q481.24 94.1 483.05 89.8Q484.85 85.5 488.6 82.35Q492.34 79.2 498.24 77.17Q502.79 75.68 508.81 74.53Q514.84 73.38 521.95 72.37Q529.05 71.36 536.83 70.2L530.84 73.54Q530.9 65.8 527.38 62.13Q523.87 58.46 515.47 58.46Q510.45 58.46 505.75 60.83Q501.05 63.2 499.17 68.91L483.92 64.13Q486.7 54.68 494.5 48.93Q502.3 43.19 515.52 43.19Q525.5 43.19 533.05 46.43Q540.61 49.67 544.31 57.1Q546.31 61.02 546.73 65.14Q547.15 69.25 547.15 74.14V120H532.52V103.78L534.94 106.46Q529.89 114.52 523.14 118.3Q516.39 122.08 506.32 122.08ZM509.62 108.77Q515.29 108.77 519.29 106.75Q523.29 104.74 525.69 101.86Q528.09 98.99 528.9 96.38Q530.2 93.2 530.4 89.08Q530.61 84.97 530.61 82.4L535.73 83.95Q528.14 85.16 522.74 86.03Q517.33 86.91 513.48 87.7Q509.63 88.49 506.64 89.48Q503.77 90.54 501.76 91.91Q499.74 93.28 498.67 95.09Q497.6 96.9 497.6 99.31Q497.6 102.04 498.96 104.18Q500.33 106.32 503 107.54Q505.67 108.77 509.62 108.77ZM592.33 122.08Q581.98 122.08 574.31 116.88Q566.65 111.68 562.42 102.75Q558.19 93.82 558.19 82.61Q558.19 71.26 562.47 62.36Q566.74 53.46 574.54 48.33Q582.35 43.19 592.96 43.19Q603.58 43.19 610.83 48.36Q618.08 53.53 621.8 62.45Q625.53 71.38 625.53 82.61Q625.53 93.81 621.78 102.74Q618.03 111.67 610.65 116.87Q603.27 122.08 592.33 122.08ZM594.87 107.15Q601.58 107.15 605.71 104.05Q609.84 100.95 611.72 95.41Q613.6 89.86 613.6 82.61Q613.6 75.33 611.71 69.8Q609.83 64.27 605.82 61.19Q601.8 58.11 595.45 58.11Q588.71 58.11 584.36 61.41Q580.02 64.71 577.93 70.27Q575.84 75.83 575.84 82.61Q575.84 89.46 577.89 95.03Q579.95 100.6 584.15 103.88Q588.35 107.15 594.87 107.15ZM613.6 120V67.52H611.57V20.35H628.34V120ZM665.89 122.08Q657.75 122.08 652.15 119Q646.55 115.93 643.69 110.8Q640.82 105.68 640.82 99.52Q640.82 94.1 642.62 89.8Q644.43 85.5 648.17 82.35Q651.91 79.2 657.82 77.17Q662.36 75.68 668.39 74.53Q674.42 73.38 681.52 72.37Q688.63 71.36 696.41 70.2L690.41 73.54Q690.47 65.8 686.96 62.13Q683.45 58.46 675.05 58.46Q670.02 58.46 665.32 60.83Q660.62 63.2 658.74 68.91L643.49 64.13Q646.27 54.68 654.08 48.93Q661.88 43.19 675.1 43.19Q685.07 43.19 692.63 46.43Q700.18 49.67 703.88 57.1Q705.89 61.02 706.31 65.14Q706.72 69.25 706.72 74.14V120H692.1V103.78L694.52 106.46Q689.47 114.52 682.71 118.3Q675.96 122.08 665.89 122.08ZM669.19 108.77Q674.87 108.77 678.87 106.75Q682.87 104.74 685.27 101.86Q687.67 98.99 688.48 96.38Q689.78 93.2 689.98 89.08Q690.18 84.97 690.18 82.4L695.3 83.95Q687.71 85.16 682.31 86.03Q676.91 86.91 673.05 87.7Q669.2 88.49 666.22 89.48Q663.34 90.54 661.33 91.91Q659.32 93.28 658.25 95.09Q657.17 96.9 657.17 99.31Q657.17 102.04 658.54 104.18Q659.91 106.32 662.58 107.54Q665.25 108.77 669.19 108.77ZM765.73 120Q758.33 121.42 751.22 121.22Q744.11 121.03 738.52 118.59Q732.94 116.16 730.04 110.82Q727.46 105.94 727.31 100.9Q727.16 95.86 727.16 89.46V24.5H743.81V88.54Q743.81 92.98 743.92 96.39Q744.02 99.79 745.33 101.96Q747.83 106.08 753.28 106.56Q758.74 107.04 765.73 106.04ZM713.62 58.34V45.26H765.73V58.34ZM800 122.08Q791.86 122.08 786.26 119Q780.66 115.93 777.79 110.8Q774.93 105.68 774.93 99.52Q774.93 94.1 776.73 89.8Q778.54 85.5 782.28 82.35Q786.02 79.2 791.93 77.17Q796.47 75.68 802.5 74.53Q808.53 73.38 815.63 72.37Q822.73 71.36 830.52 70.2L824.52 73.54Q824.58 65.8 821.07 62.13Q817.56 58.46 809.16 58.46Q804.13 58.46 799.43 60.83Q794.73 63.2 792.85 68.91L777.6 64.13Q780.38 54.68 788.19 48.93Q795.99 43.19 809.21 43.19Q819.18 43.19 826.74 46.43Q834.29 49.67 837.99 57.1Q840 61.02 840.41 65.14Q840.83 69.25 840.83 74.14V120H826.21V103.78L828.63 106.46Q823.58 114.52 816.82 118.3Q810.07 122.08 800 122.08ZM803.3 108.77Q808.98 108.77 812.98 106.75Q816.98 104.74 819.38 101.86Q821.78 98.99 822.58 96.38Q823.89 93.2 824.09 89.08Q824.29 84.97 824.29 82.4L829.41 83.95Q821.82 85.16 816.42 86.03Q811.02 86.91 807.16 87.7Q803.31 88.49 800.33 89.48Q797.45 90.54 795.44 91.91Q793.43 93.28 792.36 95.09Q791.28 96.9 791.28 99.31Q791.28 102.04 792.65 104.18Q794.02 106.32 796.69 107.54Q799.36 108.77 803.3 108.77ZM858.8 120V102.93H875.87V120Z"/></svg>')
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
        ask="Hvor kan vi spare?", reply="Her.",
        diagram_alt="Spørsmålet Hvor kan vi spare? Spredte datapunkter blir til en tydelig kurve, og svaret er merket på kurven: Her.",
        pillars=[("Innsikt", "Hva dataene sier."), ("Effektivitet", "Hvor du kan spare."),
                 ("Klarhet", "Tallene på én side."), ("Vekst", "Hvor du kan vokse.")],
        s_h1="Tjenester", s_lead="Fire steg fra rådata til en klar beslutning.",
        track=["Rådata", "Innsikt", "Effektivitet", "Klarhet", "Vekst", "Beslutning"],
        deliver=["Rapport", "Presentasjon", "Møte"],
        a_h1="Om oss",
        mission_label="Misjon", vision_label="Visjon", values_label="Verdier",
        role="Daglig leder og grunnlegger",
        bio="Energiekspert med lang erfaring fra markeder og dataanalyse." + wide(" Engasjert i energi, miljø, effektivitet, gjenbruk og optimalisering."),
        steps=["Vi finner mønstrene.", "Vi ser hva som kan bli bedre.", "Alt på én side.",
               "Vi viser muligheter.", "Du bestemmer, med fakta."],
        how_label="Slik jobber vi", who_label="Hvem du jobber med",
        prod_label="Tre måter å jobbe med oss på", ex_label="Eksempel",
        counts=["1 datasett, 4 dimensjoner", "Flerdimensjonal", "Store datamengder"],
        products=[("Rask analyse", "Ett spørsmål, ett datasett, ett klart svar. Fast pris.",
                   "Bakeri", "Hva bør vi bake mer av, og når?"),
                  ("Full analyse", "Flere datasett, kombinert og forklart. Fra en minstepris, avhengig av datasett og dimensjoner.",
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
        mission="We show companies what their own data is telling them, and how to use it to work smarter.",
        vision="By 2032, to be one of Norway's leading independent data consultancies.",
        promise="No data dumps. <br>Just clear answers" + wide(", backed by robust analysis") + ".",
        raw="Raw data", answer="Clear answer",
        ask="Where can we save?", reply="Here.",
        diagram_alt="The question Where can we save? Scattered data points become a clear curve, and the answer is marked on the curve: Here.",
        pillars=[("Insight", "What your data says."), ("Efficiency", "Where you can save."),
                 ("Clarity", "Your numbers on one page."), ("Growth", "Where you can grow.")],
        s_h1="Services", s_lead="Four steps from raw data to a clear decision.",
        track=["Raw data", "Insight", "Efficiency", "Clarity", "Growth", "Decision"],
        deliver=["Report", "Presentation", "Meeting"],
        a_h1="About us",
        mission_label="Mission", vision_label="Vision", values_label="Values",
        role="CEO and Founder",
        bio="Energy expert with extensive experience in markets and data analysis." + wide(" Engaged in energy, environment, efficiency, reuse and optimisation."),
        steps=["We find the patterns.", "We see what can be improved.", "All on one page.",
               "We show where to grow.", "You decide, on facts."],
        how_label="How we work", who_label="Who you'll work with",
        prod_label="Three ways to work with us", ex_label="Example",
        counts=["1 dataset, 4 dimensions", "Multi-dimensional", "Large sets of data"],
        products=[("Quick analysis", "One question, one set of data, one clear answer. Fixed price.",
                   "Bakery", "What should we bake more of, and when?"),
                  ("Full analysis", "Several sets of data, combined and explained. From a minimum price, depending on data sets and dimensions.",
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
    """The front page animation, drawn by hero.js: a question, raw data, and the answer. An illustration, not data.
    The intro lands on #node, where the logo starts; its place in site.css matches START in hero.js."""
    return f"""      <figure class="hero-diagram">
        <div class="stage"><canvas id="hero" role="img" aria-label="{t["diagram_alt"]}" data-ask="{t["ask"]}" data-reply="{t["reply"]}"></canvas><div id="node"></div></div>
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
    pattern = [(16, 68), (34, 52), (50, 58), (70, 24), (20, 20), (42, 24), (52, 36), (74, 50), (30, 74), (62, 74), (14, 42), (78, 72)]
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
<script src="{up}hero.js?v={stamp("hero.js")}" defer></script>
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
      <a class="logo" href="{f["home"]}" aria-label="etadata.">{LOCKUP}</a>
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
    """One small picture per product, as in the sales presentation: blue is data, orange is the answer.
    Quick: one set of data seen in four dimensions. Full: several sets, every dimension linked. Custom: a database."""
    sheet = lambda x, y, w=16, h=20: (f'<rect class="sheet" x="{x}" y="{y}" width="{w}" height="{h}" rx="3"/>'
                                      f'<path class="rows" d="M{x + 4} {y + 6}h{w - 8}M{x + 4} {y + 10}h{w - 8}M{x + 4} {y + 14}h{w - 10}"/>')
    wire = lambda pairs, cls: f'<path class="{cls}" d="' + "".join(f"M{a} {b}L{c} {d}" for (a, b), (c, d) in pairs) + '"/>'
    dots = lambda pts, r=4: "".join(f'<circle class="node" cx="{x}" cy="{y}" r="{r}"/>' for x, y in pts)
    answer = '<circle class="answer" cx="80" cy="48" r="9"/>'
    q = [(44, 16), (44, 37), (44, 59), (44, 80)]
    l1, l2, src = [(38, 14), (38, 37), (38, 59), (38, 82)], [(58, 22), (58, 48), (58, 74)], [(20, 16), (20, 48), (20, 80)]
    pics = [
        wire([((22, 48), p) for p in q], "wire") + wire([(p, (80, 48)) for p in q], "soft") + sheet(6, 38) + dots(q) + answer,
        wire([(a, b) for a in src for b in l1] + [(a, b) for a in l1 for b in l2], "wire") + wire([(p, (80, 48)) for p in l2], "soft")
        + sheet(4, 6) + sheet(4, 38) + sheet(4, 70) + dots(l1, 3.6) + dots(l2, 3.6) + answer,
        '<path class="db" d="M8 22v52c0 5 8 9 18 9s18-4 18-9V22"/><ellipse class="db top" cx="26" cy="22" rx="18" ry="8"/>'
        '<path class="db" d="M8 40c0 5 8 9 18 9s18-4 18-9M8 58c0 5 8 9 18 9s18-4 18-9"/>'
        + wire([((44, 48), (80, 48))], "soft") + dots([(54, 48), (63, 48)], 2.6) + answer,
    ]
    return [f'<svg viewBox="0 0 92 96" aria-hidden="true">{p}</svg>' for p in pics]


def services(t, f):
    cards = "".join(f"""
        <li><div class="pic">{pic}</div><div><h3>{name}</h3><p class="count">{count}</p><p>{text}</p></div>
          <div class="eg"><p class="kind">{t["ex_label"]} · {who}</p><p class="ask">{ask}</p></div></li>"""
                    for pic, count, (name, text, who, ask) in zip(product_pictures(), t["counts"], t["products"]))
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
    <section>
      <h2 class="label">{t["who_label"]}</h2>
      <div class="founder">
      <div class="photo" aria-hidden="true">HN</div>
      <div><h2>Hans Navarro</h2><p class="role">{t["role"]}</p></div>
      <p class="bio">{t["bio"]}</p>
      <ul class="tags">{skills}</ul>
      </div>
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
