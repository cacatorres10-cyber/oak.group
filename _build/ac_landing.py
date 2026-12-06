"""Landing pages de AC para o Google Ads: /air-conditioning/installation/ e /air-conditioning/repair/.
Usa o template do site (_build/services.py). Rodar: python _build/ac_landing.py"""
import os, sys, copy, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # site root
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import services as S

base = S.BY_SLUG["air-conditioning"]
AREAS = ["London", "Essex", "Brentwood", "Romford", "Hornchurch", "Upminster", "Hertfordshire", "Kent", "Surrey"]

# Avaliações reais do Google (só a que tem texto; as outras são só estrelas)
S.REVIEWS["ac-demo"] = [("Fantastic service.", "Alex Redfearn", "Google review", "")]

inst = copy.deepcopy(base)
inst.update({
  "slug": "air-conditioning/installation",
  "service_param": "ac-install",
  "title": "Home Air Conditioning Installers | Cool Summers, Warm Winters | OAK Group",
  "description": "Home air conditioning installed by the engineers who quote it. One unit cools in summer and heats in winter. Most rooms fitted in a day. Free fixed-price quote in 24 hours.",
  "schema_name": "Home air conditioning installation",
  "eyebrow": "Home Air Conditioning Installers",
  "h1": "Home Air Conditioning. <em>Fitted in a Day. Comfortable All Year.</em>",
  "lead": "One quiet wall unit that cools your bedroom in July and heats your living room in January. "
          "We survey the room, give you a fixed price, and the engineer who quotes it is the one who fits it. "
          "London and the Home Counties.",
  "facts": ["Most rooms fitted in a day", "Free fixed-price quote in 24h", "Heats in winter too", "Rated 5.0 on Google"],
  "gallery": [g for g in base["gallery"] if g[0] in ("ac-install-bedroom.jpg", "ac-living-room-winter.jpg", "ac-handover-kitchen.jpg", "ac-home-office.jpg", "ac-outdoor-unit-frost.jpg")],
  "kicker": "No more sticky nights in summer. No more <mark>cold rooms in winter</mark>. One unit does both.",
  "intro": ["A modern split air conditioner is also a heater. In winter it pulls warmth from the outside air, even on frosty mornings, "
            "and in summer it does the reverse. For every unit of electricity it uses, it gives back roughly three units of heat, "
            "so it costs less to run than a fan heater or old storage heaters.",
            "<strong>We look at the room before we price it</strong>, so the system is the right size and the number doesn't move. "
            "Pipes and cables are run neatly and hidden where the wall allows. Then we show you how to use it, and service it every year after."],
  "included_title": "What You Get",
  "included_sub": "Everything to have the right air conditioning in your home, from one team.",
  "included": [("A survey first", "We look at the room, the wall and where the outdoor unit can go before we give a price."),
               ("Fixed price", "The quote you approve is the price you pay. No surprises on the day."),
               ("Most rooms in a day", "Bedroom, living room, loft, home office or garden room. Multi-room systems get a clear timeline."),
               ("Neat finish", "Trunking and pipework kept tidy and out of sight where possible. We leave the room clean."),
               ("Heating included", "Every unit we fit heats as well as cools. A smart swap for storage heaters."),
               ("Yearly service", "The same team comes back each year to keep it efficient and quiet.")],
  "cta_title": "Get Your Fixed Price",
  "faq": [("How much does home air conditioning cost?",
           ["It depends on the room size, the unit and where the outdoor unit goes. We give you a fixed price after a quick survey, free and with no obligation."]),
          ("Can it heat my home in winter?",
           ["Yes. Every split system we fit heats as well as cools, even when it is below freezing outside."]),
          ("How long does installation take?",
           ["Most single rooms are done in a day. Multi-room systems take longer, and you get the timeline with your quote."]),
          ("Is it noisy?", ["Indoor units are whisper-quiet on low settings. We place the outdoor unit where it won't bother you or your neighbours."]),
          ("Which areas do you cover?", ["London and the Home Counties. We are based in West Horndon, Brentwood."])],
  "areas": AREAS,
  "area_title": "Home Air Conditioning Across London &amp; the Home Counties",
  "area_text": "Based in West Horndon, Brentwood. Short drive to most of London, Essex, Hertfordshire and Kent.",
})

rep = copy.deepcopy(base)
rep.update({
  "slug": "air-conditioning/repair",
  "service_param": "ac-repair",
  "title": "Air Conditioning Repair &amp; Service | Fast, Fixed Price | OAK Group",
  "description": "Air con not cooling, not heating, leaking or noisy? Local engineers repair and service most makes. Price agreed before we start.",
  "schema_name": "Air conditioning repair and servicing",
  "eyebrow": "Air Conditioning Repair &amp; Service",
  "h1": "Air Con Stopped Working? <em>We'll Get It Running Again.</em>",
  "lead": "Not cooling, not heating, dripping, noisy or showing an error code? Our engineers find the cause and fix it, "
          "on most makes, including systems we didn't fit. You know the price before we start.",
  "facts": ["Most makes repaired", "Price agreed before we start", "Yearly servicing", "Rated 5.0 on Google"],
  "gallery": [g for g in base["gallery"] if g[0] in ("ac-service-gauges.jpg", "ac-outdoor-unit-frost.jpg", "ac-handover-kitchen.jpg", "ac-commercial-roof.jpg")],
  "kicker": "Most faults are <mark>a fix, not a new unit</mark>. We tell you which, straight.",
  "intro": ["A lot of call-outs come down to blocked filters, a drain that has backed up, low refrigerant or a sensor that has failed. "
            "We test the system properly, tell you what is wrong in plain English and what it costs to put right.",
            "<strong>If a repair isn't worth it, we say so.</strong> If it is, we fix it and leave it running properly, then offer a yearly service so it doesn't happen again."],
  "included_title": "What We Fix",
  "included_sub": "Repairs and servicing for home and business air conditioning.",
  "included": [("Not cooling or not heating", "Refrigerant, sensors, fans and boards checked until we find the cause."),
               ("Leaking water", "Blocked drains and condensate pumps cleared or replaced."),
               ("Noisy or smelly units", "Coils, fans and filters cleaned; worn parts swapped."),
               ("Error codes", "Read, diagnosed and fixed on most major makes."),
               ("Yearly service", "Filters, coils, drains, pressures and a full heating and cooling test."),
               ("Business sites", "Pubs, restaurants, offices and shops, fitted around your opening hours.")],
  "cta_title": "Book a Repair or Service",
  "faq": [("Do you repair systems you didn't install?", ["Yes. We repair and service most makes. Add the make and model in the form if you have them."]),
          ("How much does a repair cost?", ["It depends on the fault. We tell you the price before we start any work."]),
          ("How often should air conditioning be serviced?", ["Once a year for most homes. Busy commercial kitchens and pubs can need more."]),
          ("Which areas do you cover?", ["London and the Home Counties. We are based in West Horndon, Brentwood."])],
  "areas": AREAS,
  "area_title": "Air Conditioning Repair Across London &amp; the Home Counties",
  "area_text": "Based in West Horndon, Brentwood. Most of London, Essex, Hertfordshire and Kent is a short drive.",
})

SWITCH_CSS = """<style>
.ac-switch{background:#141416;border-bottom:1px solid rgba(255,255,255,.08)}
.ac-switch .container{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding-block:10px}
.ac-switch a{display:flex;flex-direction:column;gap:2px;padding:10px 14px;border-radius:10px;border:1px solid rgba(255,255,255,.14);color:#fff;text-decoration:none;font-family:'IBM Plex Sans',sans-serif}
.ac-switch a strong{font-family:'Big Shoulders Display',sans-serif;font-size:1.15rem;text-transform:uppercase;letter-spacing:.02em}
.ac-switch a span{font-size:.8rem;opacity:.7}
.ac-switch a[aria-current="page"]{background:var(--red);border-color:var(--red)}
.ac-switch a[aria-current="page"] span{opacity:.9}
.rv-strip{display:grid;gap:20px;align-items:center}
@media(min-width:900px){.rv-strip{grid-template-columns:auto 1fr}}
.rv-score{font-family:'Big Shoulders Display',sans-serif;font-size:4.5rem;line-height:.9;color:var(--ink)}
.rv-score small{display:block;font:500 .9rem 'IBM Plex Sans',sans-serif;color:#555;margin-top:6px}
.rv-stars{color:#F5B301;font-size:1.4rem;letter-spacing:2px}
.rv-quote{font-size:1.25rem;margin:6px 0 10px}
.rv-names{font-size:.9rem;color:#555}
.sticky-cta{transform:translateY(110%);transition:transform .25s ease}
.sticky-cta.is-on{transform:none}
</style>"""

RV_STRIP = """<div class="rv-strip">
      <div class="rv-score">5.0<small>on Google reviews</small></div>
      <div>
        <div class="rv-stars" aria-label="5 out of 5">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
        <p class="rv-quote">&ldquo;Fantastic service.&rdquo; <strong>Alex R.</strong></p>
        <p class="rv-names">Also rated 5 stars by Mark A., Michael C., Charlie W., Andy M., Lewis H., Melanie S. and more.</p>
      </div>
    </div>"""

STICKY_JS = """<script>
// Bottom bar only appears once the hero buttons have scrolled out of view (never 4 buttons at once)
(function(){var bar=document.querySelector('.sticky-cta'),hero=document.querySelector('.hero-ctas');
if(!bar||!hero){bar&&bar.classList.add('is-on');return;}
function upd(){bar.classList.toggle('is-on',hero.getBoundingClientRect().bottom<0);}
addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);upd();})();
</script>
"""

def switch(cur):
    def a(slug, t, s):
        c = ' aria-current="page"' if slug == cur else ""
        return f'<a href="../{slug}/"{c}><strong>{t}</strong><span>{s}</span></a>'
    return ('<div class="ac-switch"><div class="container">'
            + a("installation", "New Installation", "Air con for your home")
            + a("repair", "Repair &amp; Service", "Fix or service a unit")
            + "</div></div>")

for p, folder in ((inst, "installation"), (rep, "repair")):
    p["related"] = ["garden-rooms", "building-works", "landscaping"]
    p["why"] = [("Local engineers", "Based in West Horndon, Brentwood, with London and the Home Counties a short drive away."), base["why"][1], base["why"][2]]
    S.REVIEWS[p["slug"]] = S.REVIEWS["ac-demo"]
    html = S.page(p)
    html = re.sub(r'<div class="review-grid">.*?</div>\s*</div>\s*</section>', lambda m: RV_STRIP + '\n  </div>\n</section>', html, count=1, flags=re.S)
    # pages live 2 levels deep (/air-conditioning/installation/): fix relative links
    html = html.replace('"../', '"../../').replace("'../", "'../../")
    html = html.replace("</head>", SWITCH_CSS + "\n</head>", 1)
    html = html.replace('<header class="svc-hero">', switch(folder) + '\n\n<header class="svc-hero">', 1)
    html = html.replace("</body>", STICKY_JS + '</body>', 1)
    out = os.path.join(ROOT, "air-conditioning", folder)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8", newline="\n").write(html)
    print("wrote", folder)

with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
    f.write(S.sitemap())
print("wrote sitemap.xml")
