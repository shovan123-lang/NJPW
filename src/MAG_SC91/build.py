#!/usr/bin/env python3
"""Build the Weekly Report Summer Crush '91 tour special (NJPW) as one HTML file, 8 letter pages.
Pages are 8.5in x 11in (816 x 1056 px) = MagCloud's 8.25 x 10.75 trim plus 1/8in bleed.
All text stays at least 36px (0.375in) from every page edge."""
import html, pathlib

ACC = '#B5121B'   # red accent, same as the AJPW special
YEL = '#E9B949'   # gold, for type on dark grounds
BAND = '#B5121B'  # New Japan red, for the top bands
INK = '#16130F'
BLK = '#0B0A09'
FONT = 'file:///usr/share/fonts/truetype/google-fonts/ofl'

E = html.escape

# ---------------- tour data (from data/njpw.js) ----------------
NIGHTS = [
 # n, date, day, city, venue, crowd, gate, card, main
 (1, '7/4', 'Thu', 'Tokyo', 'Korakuen Hall', 1750, 56000, '***1/4', 'Chōshu d. Bigelow · IWGP · *****'),
 (2, '7/5', 'Fri', 'Niigata', 'City Gymnasium', 2800, 61600, '***1/4', 'Chono & Rotunda d. Chōshu & Kido'),
 (3, '7/6', 'Sat', 'Osaka', 'Prefectural Gym', 5000, 125000, '**1/2', 'Chōshu d. Rotunda · IWGP'),
 (4, '7/10', 'Wed', 'Nagoya', 'Aichi Prefectural Gym', 4000, 100000, '***', 'Hashimoto, Mutoh & Chono win six-man'),
 (5, '7/13', 'Sat', 'Abashiri', 'City Gymnasium', 2000, 26000, '**1/2', 'Chōshu, Hirata & Hashimoto d. Samoans & Norton'),
 (6, '7/14', 'Sun', 'Hiroshima', 'Sun Plaza Hall', 2000, 50000, '**1/4', 'Hirata wins by DQ over Samu'),
 (7, '7/18', 'Thu', 'Fukuoka', 'Hakata Star Lanes', 2000, 50000, '**', 'Chono submits Kido (STF)'),
 (8, '7/19', 'Fri', 'Sapporo', 'Nakajima Sports Center', 5000, 125000, '**3/4', 'Chōshu d. Mutoh (non-title)'),
 (9, '7/22', 'Mon', 'Sendai', 'Miyagi Prefectural Gym', 3700, 92500, '***1/4', 'Mutoh makes Inoki submit (STF)'),
 (10, '7/29', 'Mon', 'Morioka', 'Iwate Prefectural Gym', 3100, 77500, '**1/2', 'Chono makes Fujinami submit (STF)'),
 (11, '7/30', 'Tue', 'Tokyo', 'Ryōgoku Kokugikan', 11000, 440000, '***1/2', 'Chōshu d. Chono · IWGP · ****3/4'),
]
FANS = sum(n[5] for n in NIGHTS); GATE = sum(n[6] for n in NIGHTS)
assert FANS == 42350 and GATE == 1203600, (FANS, GATE)
money = lambda v: f'${v:,.0f}'

# ---------------- shared pieces ----------------
CSS = f"""
@font-face{{font-family:'Cond';src:url('{FONT}/roboto/Roboto[wdth,wght].ttf');font-weight:100 900;font-stretch:75% 100%}}
@font-face{{font-family:'Serif';src:url('{FONT}/gelasio/Gelasio[wght].ttf');font-weight:400 700;font-style:normal}}
@font-face{{font-family:'Serif';src:url('{FONT}/gelasio/Gelasio-Italic[wght].ttf');font-weight:400 700;font-style:italic}}
@page{{size:8.75in 11in;margin:0}}
*{{box-sizing:border-box}}
html,body{{margin:0;padding:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.page{{width:840px;height:1056px;position:relative;overflow:hidden;page-break-after:always;break-after:page}}
.page:last-child{{page-break-after:auto;break-after:auto}}
.c{{font-family:'Cond',sans-serif;font-stretch:78%}}
.a{{font-family:Anton,Impact,sans-serif;font-weight:400}}
.jp{{font-family:'Noto Sans CJK JP',sans-serif;font-weight:900}}
.jps{{font-family:'Noto Serif CJK JP',serif;font-weight:700}}
.inner{{background:#fff;color:{INK};font-family:'Serif',Georgia,serif;display:flex;flex-direction:column;padding:0 60px 40px}}
.band{{margin:0 -60px;background:{BAND};color:#fff;padding:38px 60px 14px;border-bottom:6px solid {BLK};display:flex;justify-content:space-between;align-items:flex-end;gap:20px}}
.band .k1{{font-family:'Cond',sans-serif;font-stretch:78%;font-size:13px;letter-spacing:.16em;text-transform:uppercase;font-weight:600}}
.band .k2{{font-family:'Cond',sans-serif;font-stretch:78%;font-weight:700;font-size:14px;letter-spacing:.18em;text-transform:uppercase;color:{YEL};margin-top:4px}}
.band h2{{margin:4px 0 0;font-family:Anton,Impact,sans-serif;font-weight:400;font-size:58px;line-height:.92;text-transform:uppercase;color:#fff}}
.band .jpt{{font-family:'Noto Sans CJK JP',sans-serif;font-weight:900;font-size:54px;line-height:1;white-space:nowrap;color:#fff;-webkit-text-stroke:10px {BLK};paint-order:stroke fill;filter:drop-shadow(4px 4px 0 {YEL});margin-bottom:2px}}
.dek{{margin:12px 0 0;font-style:italic;font-size:15.5px;line-height:1.4;max-width:700px}}
.cols{{column-count:2;column-gap:22px;font-size:12.6px;line-height:1.44;text-wrap:pretty}}
.cols p,.txt p{{margin:0 0 8px}}
.lead{{font-family:'Cond',sans-serif;font-stretch:78%;font-weight:700;text-transform:uppercase;letter-spacing:.03em;color:{ACC};font-size:13.5px}}
.box{{background:{INK};color:#F3EDE2;padding:12px}}
.box .h{{font-family:'Cond',sans-serif;font-stretch:78%;font-weight:700;font-size:14px;letter-spacing:.2em;text-transform:uppercase;border-bottom:1px solid #5A534A;color:{YEL};padding-bottom:6px}}
.box .rows{{display:flex;flex-direction:column;gap:4px;margin-top:8px;font-family:'Cond',sans-serif;font-stretch:82%;font-size:12.5px;line-height:1.28}}
.box .rows b{{font-weight:700}}
.box .rows span{{color:#C9BFB0}}
.frame{{border:2px solid {INK};padding:11px 13px}}
.frame .h,.rule .h{{font-family:'Cond',sans-serif;font-stretch:78%;font-weight:700;font-size:14px;letter-spacing:.2em;text-transform:uppercase}}
.rule{{border-top:4px solid {ACC};padding-top:8px;font-family:'Cond',sans-serif;font-stretch:82%;font-size:13px;line-height:1.5}}
.kv{{display:flex;justify-content:space-between;gap:8px}}
.foot{{display:flex;justify-content:space-between;align-items:center;font-family:'Cond',sans-serif;font-stretch:78%;font-size:12.5px;letter-spacing:.14em;text-transform:uppercase;padding-top:8px;margin-top:auto}}
.foot .pn{{font-family:Anton,sans-serif;font-size:18px;letter-spacing:0;background:{ACC};color:#fff;padding:1px 8px}}
.panel{{position:relative;overflow:hidden;background:{BLK};color:#fff}}
.quote{{font-family:Anton,sans-serif;text-transform:uppercase;font-size:27px;line-height:1.02;color:{ACC};border-top:4px solid {INK};border-bottom:4px solid {INK};padding:10px 0;margin:4px 0 10px}}
.quote small{{display:block;font-family:'Cond',sans-serif;font-stretch:78%;font-size:12.5px;letter-spacing:.14em;color:{INK};margin-top:6px}}
table{{border-collapse:collapse;width:100%}}
"""

def foot(n):
    return f'<div class="foot"><span class="pn">{n:02d}</span><span>Summer Crush \'91 · Tour Special · Weekly Report</span></div>'

def band(k1, k2, title, jp):
    return f'''<div class="band"><div><div class="k1">{k1}</div><div class="k2">{k2}</div><h2>{title}</h2></div><div class="jpt" aria-hidden="true">{jp}</div></div>'''

def namepanel(name, jp, line1, line2, h, accent=ACC, big=64):
    """A designed panel in place of a photo: big name treatment, Japanese name behind, two stat lines."""
    return f'''<div class="panel" style="height:{h}px;background:radial-gradient(circle at 30% 30%, #3a0a0c 0, {BLK} 75%)">
  <div class="jp" aria-hidden="true" style="position:absolute;right:-6px;top:-10px;font-size:{int(h*0.62)}px;line-height:1;color:{accent};opacity:.32;white-space:nowrap">{jp}</div>
  <div style="position:absolute;left:14px;right:14px;bottom:12px">
    <div class="a" style="font-size:{big}px;line-height:.9;text-transform:uppercase;color:#fff">{name}</div>
    <div class="c" style="font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{YEL};margin-top:6px">{line1}</div>
    <div class="c" style="font-size:12.5px;letter-spacing:.08em;text-transform:uppercase;color:#C9BFB0">{line2}</div>
  </div></div>'''

def belt_svg(w):
    # a generic championship belt drawing: strap, side plates and a big centre plate. Not a replica of any real belt.
    return f'''<svg viewBox="0 0 600 220" width="{w}" aria-hidden="true">
 <defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF3A6"/><stop offset=".45" stop-color="#E2B635"/><stop offset="1" stop-color="#8A6212"/></linearGradient></defs>
 <rect x="0" y="70" width="600" height="80" rx="38" fill="#1A1A1A" stroke="#3a3a3a" stroke-width="3"/>
 <g fill="url(#g)" stroke="#5c430c" stroke-width="2">
  <rect x="70" y="80" width="80" height="60" rx="12"/><rect x="450" y="80" width="80" height="60" rx="12"/>
  <path d="M300 8 L392 40 L410 110 L392 180 L300 212 L208 180 L190 110 L208 40 Z"/>
 </g>
 <path d="M300 30 L372 55 L386 110 L372 165 L300 190 L228 165 L214 110 L228 55 Z" fill="none" stroke="#7a5a10" stroke-width="3"/>
 <text x="300" y="104" text-anchor="middle" font-family="Anton" font-size="44" fill="#3d2b05">IWGP</text>
 <text x="300" y="142" text-anchor="middle" font-family="Cond" font-stretch="78%" font-weight="700" font-size="20" letter-spacing="3" fill="#3d2b05">HEAVYWEIGHT</text>
 <circle cx="110" cy="110" r="16" fill="{ACC}" stroke="#5c430c" stroke-width="2"/><circle cx="490" cy="110" r="16" fill="{ACC}" stroke="#5c430c" stroke-width="2"/>
</svg>'''

pages = []

# ================= PAGE 1: COVER =================
pages.append(f'''<div class="page" style="background:{BLK};font-family:'Cond',sans-serif;font-stretch:80%">
 <div style="position:absolute;left:0;top:0;width:840px;height:276px;background:{BAND};color:#fff;border-bottom:6px solid {YEL}">
  <div style="position:absolute;left:56px;top:38px;font-size:13px;letter-spacing:.12em;text-transform:uppercase;font-weight:600">Summer Crush '91 · Tour Special · TNM World Wrestling Report</div>
  <div class="jp" style="position:absolute;left:58px;top:60px;font-size:44px;line-height:1;color:{YEL};transform:skewX(-10deg)">週刊</div>
  <div class="jp" style="position:absolute;left:174px;top:68px;font-size:25px;line-height:1;color:#fff">長州、IWGP防衛！ 蝶野のSTF破る</div>
  <div class="jp" aria-label="Weekly Report" style="position:absolute;left:46px;top:104px;font-size:146px;line-height:1;letter-spacing:-.02em;color:#fff;-webkit-text-stroke:14px {BLK};paint-order:stroke fill;filter:drop-shadow(6px 6px 0 {YEL})">リポート</div>
  <div class="jps" aria-hidden="true" style="position:absolute;left:78px;top:162px;font-size:27px;line-height:1;letter-spacing:.85em;color:{YEL}">真夏の両国決戦</div>
  <div style="position:absolute;right:56px;top:44px;width:136px;height:50px;border-radius:50%;background:{YEL};border:3px solid #fff;box-shadow:0 0 0 2px {INK};color:{INK};display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:12.5px;font-weight:700;letter-spacing:.12em;line-height:1.15;text-transform:uppercase"><span>New Japan</span><span>1991</span></div>
  <div style="position:absolute;right:52px;top:110px;text-align:right">
   <div style="font-size:14px;font-weight:700;letter-spacing:.14em">TOUR SPECIAL</div>
   <div class="a" style="font-size:100px;line-height:.95">8/13</div>
  </div>
 </div>

 <img src="img/choshu.png" alt="Riki Chōshu with the IWGP belt" style="position:absolute;left:0;bottom:0;width:600px;height:560px;object-fit:cover;object-position:50% 12%;display:block;-webkit-mask-image:linear-gradient(to left,transparent 0,#000 90px),linear-gradient(to bottom,transparent 0,#000 80px);-webkit-mask-composite:source-in;mask-image:linear-gradient(to left,transparent 0,#000 90px),linear-gradient(to bottom,transparent 0,#000 80px);mask-composite:intersect">
 <div style="position:absolute;left:56px;bottom:44px;font-size:14px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#fff;text-shadow:0 1px 3px #000">Riki Chōshu · IWGP Heavyweight Champion</div>
 <div style="position:absolute;left:56px;top:300px;width:470px;color:#fff">
  <div class="a" style="font-size:44px;line-height:.98;text-transform:uppercase;color:{YEL}">Chōshu Breaks<br>the STF</div>
  <div style="margin-top:10px;display:flex;flex-direction:column;gap:5px;font-size:17px;line-height:1.25">
   <div><b style="color:{YEL}">STING ARRIVES</b> · Saves Inoki, enters the G1</div>
   <div><b style="color:{YEL}">MUTOH PINS INOKI</b> · Slaps away the handshake</div>
   <div><b style="color:{YEL}">LIGER vs. SAMURAI</b> · **** for the Junior title</div>
   <div><b style="color:{YEL}">11 NIGHTS</b> · {FANS:,} fans · {money(GATE)}</div>
  </div>
 </div>

 <div style="position:absolute;right:52px;top:300px;display:flex;gap:10px;align-items:flex-start">
  <div class="jp" style="writing-mode:vertical-rl;font-size:104px;line-height:1;color:{YEL};-webkit-text-stroke:8px {INK};paint-order:stroke fill;filter:drop-shadow(4px 4px 0 #000)">長州王座死守</div>
  <div class="jp" style="writing-mode:vertical-rl;font-size:38px;line-height:1;color:{YEL};-webkit-text-stroke:5px {INK};paint-order:stroke fill">武藤、猪木超え・スティング参戦</div>
 </div>

 <div style="position:absolute;right:56px;bottom:40px;text-align:right;color:#fff">
  <div style="display:flex;align-items:flex-end;justify-content:flex-end;gap:6px">
   <span class="jp" style="font-size:14px;line-height:1.1">特別<br>定価</span>
   <span class="a" style="font-size:40px;line-height:.9">420</span>
   <span class="jp" style="font-size:16px">円</span>
  </div>
  <div style="font-size:12px;letter-spacing:.1em;margin-top:4px">TNM WORLD WRESTLING REPORT</div>
 </div>
</div>''')

# ================= PAGE 2: THE FINALE =================
card = [
 ('Ohara', 'd. Nishimura', 'Debuts · Boston crab · 8:19 · -**1/4'),
 ('Hamada, Mascaras & Dos Caras', 'd. Honaga, Mando & Kobayashi', 'Flying bodypress · 10:52 · ***3/4'),
 ('Tenzan, Keith Hart & Neidhart', 'd. Halme, Goto & Patera', 'Mountain Bomb · 15:10 · ***1/4'),
 ('Bigelow', 'd. Scott Norton', 'Greetings from Asbury Park · 12:36 · ***3/4'),
 ('Fujinami & Koshinaka', 'd. Singh & Kim Duk', 'Dragon suplex · 15:18 · **1/2'),
 ('Hirata & Hashimoto', 'd. the Samoans', 'IWGP Tag · DDT · 14:17 · *3/4'),
 ('Liger', 'd. El Samurai', 'IWGP Junior · moonsault · 18:48 · ****'),
 ('Mutoh', 'd. Antonio Inoki', 'Moonsault · 16:24 · ****'),
 ('Chōshu', 'd. Masahiro Chono', 'IWGP · Riki lariato · 26:26 · ****3/4'),
]
card_html = ''.join(f'<div><b>{E(a)}</b> {E(b)}<br><span>{E(c)}</span></div>' for a, b, c in card)
pages.append(f'''<div class="page inner">
 {band('The Finale · Ryōgoku Kokugikan · Tokyo · July 30, 1991', "Summer Crush '91 finale · Night 11", 'Chōshu Breaks<br>the STF', '両国決戦')}
 <p class="dek">Masahiro Chono got the STF on the champion twice. The second time, Riki Chōshu was in it for 23 seconds before he found the bottom rope. Then the lariats started, and the third one ended it at 26:26.</p>
 <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:22px;margin-top:16px;flex-grow:1;min-height:0">
  <div style="grid-column:span 2" class="cols">
   <p><span class="lead">The neck.</span> Chono came into the main event with Sting's boot print on him and a title to win, and he went straight for the neck he hurt with the STF in Sapporo eleven nights earlier. The yakuza kick dropped Chōshu midway through, and the STF went on in the middle of the ring. Chōshu dragged himself to the ropes. Chono stayed on him with the armbar and got the hold on again, and the Kokugikan counted along with every second Chōshu stayed in it. Twenty-three of them.</p>
   <p><span class="lead">The lariats.</span> Chōshu got loose and the match turned on one swing of the right arm. Chono kicked out of a powerslam and the first Riki lariato at two and nine, and the old building was screaming. The third lariato put him down for good. Chōshu has now beaten Bigelow, Rotunda and Chono for the IWGP title in one tour, and he closed the night with the belt on his shoulder and the G1 Climax field in his hand.</p>
   <p><span class="lead">Bigelow wins the war.</span> Scott Norton threw lariat after lariat and the crowd booed every one. Bam Bam Bigelow pressed him over his head for a near fall, then landed Greetings from Asbury Park at 12:36. Bigelow signed with New Japan on opening night. He leaves the tour in the G1's A Block.</p>
   <p><span class="lead">Duk's streak is over.</span> Kim Duk went eight nights without losing. Tatsumi Fujinami, on the knee Chono hurt in Morioka, took Duk's armbars and Tiger Jeet Singh's interference and finished him with a backdrop and a dragon suplex at 15:18. Duk ends Summer Crush 8–1.</p>
   <p><span class="lead">The champions hold.</span> With Afa nowhere in sight this time, Junji Hirata and Shinya Hashimoto wore the Samoans down. Hashimoto got a standing ovation for a kneelock on Kokina and beat him with a headbutt and the DDT at 14:17.</p>
   <p><span class="lead">Tenzan gets even.</span> Tony Halme kept coming back in to lay out Keith Hart, but Hiroyoshi Tenzan pinned Ken Patera with the Mountain Bomb at 15:10, a week after Halme made him pass out in Sendai. It was Tarzan Goto's last night in New Japan.</p>
   <p><span class="lead">The masks and the young lions.</span> Gran Hamada threw Norio Honaga off the top rope and finished him with a flying bodypress, with Mil Mascaras and Dos Caras in his corner. The show opened with two debuts: Michiyoshi Ohara made Osamu Nishimura submit to the Boston crab at 8:19.</p>
  </div>
  <div style="display:flex;flex-direction:column;gap:12px">
   <figure style="margin:0"><img src="img/chono_stf.png" alt="Masahiro Chono applying the STF" style="width:100%;height:118px;object-fit:cover;display:block;border:2px solid #16130F"><figcaption class="c" style="font-size:12px;line-height:1.25;margin-top:4px"><b>Masahiro Chono</b> · the STF, twice, and not enough</figcaption></figure>
   <div class="box" style="padding:10px 11px"><div class="h">The Card</div><div class="rows" style="font-size:11.6px;line-height:1.2">{card_html}</div></div>
   <div class="rule"><div class="h">The House</div>
    <div class="kv"><span>Attendance</span><b>11,000 (sellout)</b></div>
    <div class="kv"><span>Average ticket</span><b>$40</b></div>
    <div class="kv"><span>Gate</span><b>$440,000</b></div>
    <div class="kv"><span>Merchandise</span><b>$16,500</b></div>
    <div class="kv"><span>Card rating</span><b>***1/2</b></div>
   </div>
  </div>
 </div>
 {foot(2)}
</div>''')

# ================= PAGE 3: INOKI, MUTOH, STING =================
stf = [('Tony Halme', 'Osaka 7/6', 'Chono'), ('Hiroshi Hase', 'Abashiri 7/13', 'Chono'), ('Osamu Kido', 'Fukuoka 7/18', 'Chono'),
       ('Antonio Inoki', 'Sendai 7/22', 'Mutoh'), ('Tatsumi Fujinami', 'Morioka 7/29', 'Chono')]
stf_html = ''.join(f'<div class="kv" style="border-bottom:1px solid #d9d2c4;padding:3px 0"><span><b>{a}</b> · {b}</span><span>{c}</span></div>' for a, b, c in stf)
pages.append(f'''<div class="page inner">
 {band('Special singles · Sumo Hall · July 30', 'The Inoki story of the summer', 'Mutoh Pins Inoki.<br>Then Sting.', '猪木超え')}
 <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:22px;margin-top:16px;flex-grow:1;min-height:0">
  <div style="display:flex;flex-direction:column;gap:12px">
   <figure style="margin:0"><img src="img/sting.jpg" alt="Sting in his New Japan debut" style="width:100%;height:265px;object-fit:cover;object-position:30% 20%;display:block;border:2px solid #16130F"><figcaption class="c" style="font-size:12px;line-height:1.25;margin-top:4px"><b>Sting</b> · the New Japan debut nobody saw coming</figcaption></figure>
   <div class="frame"><div class="h">The STF Count</div>
    <div style="font-family:'Cond',sans-serif;font-stretch:82%;font-size:12.5px;margin-top:6px">{stf_html}
     <div style="margin-top:6px;font-family:'Serif',serif;font-size:11.8px;line-height:1.4">Chono's hold beat five men on the tour, one of them through Mutoh. It didn't beat Chōshu, who escaped it twice at Sumo Hall.</div></div>
   </div>
  </div>
  <div style="grid-column:span 2;display:flex;flex-direction:column">
   <figure style="margin:0 0 10px"><img src="img/mutoh_inoki.png" alt="Keiji Mutoh and Antonio Inoki face to face" style="width:100%;height:205px;object-fit:cover;object-position:50% 30%;display:block;border:2px solid #16130F"><figcaption class="c" style="font-size:12px;margin-top:4px"><b>Mutoh and Inoki</b> · face to face, and neither one blinked</figcaption></figure>
   <div class="cols" style="font-size:12.2px;line-height:1.4">
    <p><span class="lead">Niigata, July 5.</span> It started as a stare-down. Keiji Mutoh and Bam Bam Bigelow beat Antonio Inoki and Corporal Kirchner on the second night of the tour, and when the bell rang Mutoh and Inoki stood nose to nose and neither one blinked.</p>
    <p><span class="lead">Sendai, July 22.</span> Seventeen days later Mutoh did what nobody in New Japan does. In the main event he locked Inoki in the STF, Masahiro Chono's hold, and Inoki submitted at 21:19. Chōshu and Chono fought all the way to the back. Then Inoki got up, took the microphone, told Mutoh he has fighting spirit and accepted him for Sumo Hall. He sent Sendai home with "1, 2, 3, Daa!"</p>
    <p><span class="lead">Morioka, July 29.</span> The night before, Mutoh needed only three words. "Inoki is mine."</p>
    <p><span class="lead">Sumo Hall, July 30.</span> Inoki came for revenge and nearly had it. He put Mutoh in the STF twice, the hold that beat him in Sendai, and the crowd stood for him both times. Mutoh got out of both. Then he went up top and came off with the moonsault at 16:24, and it was over. The fans filled the ring with debris. Inoki got to his feet and offered his hand, and Mutoh slapped it away.</p>
    <p>Chono ran out from the back. The two of them stomped Inoki down, Chono locked on the STF, and Mutoh flashed the STF sign at the camera.</p>
    <p><span class="lead">The lights went out.</span> When they came back up, Sting was sprinting down the aisle. He cleared the ring, crushed Chono in the corner with the Stinger Splash and sent Chono and Mutoh over the bottom rope. Inoki stood up and raised Sting's hand to all four sides of the building.</p>
    <p>Sting took the microphone. He said he came to Japan for the G1 Climax, and that Chono and Mutoh are the first names on his list. Two hours later Chōshu put him in the A Block, with Chono.</p>
   </div>
   <div class="quote" style="margin-top:auto;font-size:21px">"I came to Japan for the G1 Climax. Chono and Mutoh are the first names on my list."<small>— Sting, Sumo Hall, July 30</small></div>
  </div>
 </div>
 {foot(3)}
</div>''')

# ================= PAGE 4: THE JUNIORS =================
samurai = [('7/4', 'Korakuen', 'Lost to the Pegasus Kid in 0:32'), ('7/5', 'Niigata', 'Lost to Liger, IWGP Junior · ***3/4'),
           ('7/14', 'Hiroshima', 'd. Akira Nogami · swinging DDT'), ('7/18', 'Fukuoka', 'd. Norio Honaga · swinging DDT · ***'),
           ('7/19', 'Sapporo', 'd. Gran Hamada · backdrop driver · ***'), ('7/22', 'Sendai', 'With Kobayashi, d. Nogami & Honaga · ***'),
           ('7/29', 'Morioka', 'Lost with Honaga to Liger & Kobayashi'), ('7/30', 'Sumo Hall', 'Lost to Liger, IWGP Junior · ****')]
sam_html = ''.join(f'<div class="kv" style="padding:2px 0;border-bottom:1px solid #3a352f"><span><b>{d}</b> {c}</span><span style="text-align:right">{r}</span></div>' for d, c, r in samurai)
pages.append(f'''<div class="page inner">
 {band('IWGP Junior title · Sumo Hall · July 30', 'The juniors', 'Liger Comes Home', 'ジュニアの夏')}
 <p class="dek">Jushin Liger spent two weeks of the tour in America and Mexico. While he was gone, El Samurai beat everyone in front of him and earned the title shot. Liger came home and kept the belt in the best junior match of the summer.</p>
 <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:22px;margin-top:16px;flex-grow:1;min-height:0">
  <div style="grid-column:span 2" class="cols">
   <p><span class="lead">The first shot.</span> Liger beat El Samurai with the moonsault in Niigata on the second night of the tour (***3/4). In Osaka the next night, the office announced the Pegasus Kid as his challenger for Sumo Hall. The Kid had beaten Samurai on opening night in 32 seconds.</p>
   <p><span class="lead">The neck.</span> The Kid never got there. He beat Mando Guerrero in Abashiri (***1/2), then hurt his neck against Osamu Kido in Hiroshima on July 14 and was off the rest of the tour. In the dressing room that night it was ice in a towel and a long bus ride.</p>
   <p><span class="lead">Samurai's run.</span> With the title match open, El Samurai went on a tear. He beat Akira Nogami in Hiroshima, Norio Honaga in Fukuoka and Gran Hamada in Sapporo with the backdrop driver, and on July 19 the office named him Liger's challenger.</p>
   <p><span class="lead">Coming home.</span> Liger came back in Morioka on July 29, pinned Honaga with the moonsault and turned around to find Samurai standing in front of him, close enough to hear him breathe. Neither said a word. Liger had plenty to say afterward. "Tomorrow at Sumo Hall I want the best El Samurai there is."</p>
   <p><span class="lead">Sumo Hall.</span> He got him. Samurai dove on Liger with a plancha and a tope suicida in the first minutes and kicked out of everything Liger threw for eighteen minutes. The moonsault finally ended it at 18:48, ****. Samurai left to a standing ovation of his own.</p>
   <p><span class="lead">The masked men.</span> The other junior story of the tour was Gran Hamada and Mando Guerrero. Hamada confronted Liger on opening night and spent the tour feuding with Mando, and their singles match in Sendai went 14:11 at ****1/4, Hamada winning with the flying bodypress. At Sumo Hall Hamada brought Mil Mascaras and Dos Caras with him and the crowd went crazy.</p>
  </div>
  <div style="display:flex;flex-direction:column;gap:12px">
   <figure style="margin:0"><img src="img/liger.jpg" alt="Jushin Liger" style="width:100%;height:200px;object-fit:cover;object-position:50% 0;display:block;border:2px solid #16130F"><figcaption class="c" style="font-size:12px;line-height:1.25;margin-top:4px"><b>Jushin Liger</b> · IWGP Junior Champion</figcaption></figure>
   <div class="box"><div class="h">El Samurai's Summer</div><div class="rows" style="font-size:11.4px;gap:1px">{sam_html}</div></div>
   <div class="rule"><div class="h">Best junior matches</div>
    <div class="kv"><span>Hamada vs. Mando, Sendai</span><b>****1/4</b></div>
    <div class="kv"><span>Liger vs. Samurai, Sumo Hall</span><b>****</b></div>
    <div class="kv"><span>Liger vs. Samurai, Niigata</span><b>***3/4</b></div>
   </div>
  </div>
 </div>
 {foot(4)}
</div>''')

# ================= PAGES 5-6: THE ROAD =================
road = {
 1: ('The match of the summer', 'Chōshu kept the IWGP title against Bam Bam Bigelow with the Riki lariato at 25:55, *****. Bigelow signed with New Japan that night. Chōshu announced the first G1 Climax for August and called out Chono for Sumo Hall, and New Japan and WCW announced a working relationship.'),
 2: ('New tag champions', 'Junji Hirata pinned Hiroshi Hase with the Machine Suplex, and Hirata and Hashimoto took the IWGP Tag titles. Kim Duk ended a 55:59 eight-man with a power bomb on Dos Caras, ****3/4. Liger kept the Junior title over El Samurai. Chono pinned Chōshu with a roll-up in the main and named Mike Rotunda the next challenger.'),
 3: ('Rotunda gets his shot', 'Chōshu beat Rotunda with the Riki lariato. Honaga and Kim Duk beat Hase and Gaylord in 27:51, ****1/4, and Koshinaka power-bombed Keith Hart in a ****1/4 tag. Chono beat Tony Halme with the STF and flashed the STF sign at the camera.'),
 4: ('Two minutes, 26 seconds', 'The Samoans beat Chōshu and Hiro Saito in 2:26, Kokina pinning Saito with a double splash, and Chōshu was helped out holding his ribs. Kido and Kimura beat the Blue Blazer and the Pegasus Kid in 35:12, ****. Koshinaka passed out in Tiger Jeet Singh\'s Tiger Claw.'),
 5: ('The STF claims Hase', 'Chono made Hiroshi Hase submit to the STF in 22:11. Chōshu pinned Scott Norton with a diving lariat, then told the Samoans they had picked the wrong man, and Hashimoto offered them the tag belts. Chono\'s last words to the crowd: "Sumo Hall."'),
 6: ('The Kid goes down', 'The Pegasus Kid beat Osamu Kido but hurt his neck and was off the tour. Mutoh pinned Koshinaka with the moonsault, ****. Hashimoto missed the show and Tenzan took his place. After a DQ in the main, the Samoans beat down Hirata, and Chōshu promised to stand with him every night until Sumo Hall.'),
 7: ('Kido falls, Halme snaps', 'Chono made Osamu Kido submit to the STF and held up the STF sign: Kido tonight, Chōshu at Sumo Hall. Kensuke Sasaki filled in on Chono\'s side and stood with him after. Tony Halme lost again, his fifth straight, and shoved referee Tiger Hattori. Kim Duk went to 6–0.'),
 8: ('Chōshu beats Mutoh, then Chono strikes', 'Chōshu beat Mutoh with a diving lariat in 18:18, non-title, and Chono locked the STF on him after. Young lions pulled Chono off. Chōshu, holding his neck: "I am still the champion. Sumo Hall." El Samurai was named Liger\'s challenger, and the Samoans got their tag title shot.'),
 9: ('Inoki taps', 'Mutoh made Antonio Inoki submit to the STF at 21:19, and Inoki answered by accepting him for Sumo Hall. Aoyagi and Goto went 16:05 to a draw in a Texas Death match and Hamada beat Mando, both ****1/4. Halme made Tenzan pass out in a backbreaker.'),
 10: ('One more STF', 'Chono made Tatsumi Fujinami submit to the STF at 15:36: "Tomorrow night the STF takes your belt." Mutoh: "Inoki is mine." Liger came home and pinned Honaga. Kim Duk went to 8–0, and Tenzan had the match of the night in the opener.'),
}
def night(nn):
    n, d, day, city, venue, crowd, gate, cr, main = NIGHTS[nn-1]
    head, body = road[nn]
    return f'''<div style="display:grid;grid-template-columns:118px 1fr;gap:14px;padding:10px 0;border-top:2px solid {INK}">
  <div style="font-family:'Cond',sans-serif;font-stretch:78%">
   <div class="a" style="font-size:34px;line-height:.9;color:{ACC}">{d}</div>
   <div style="font-weight:700;font-size:13px;letter-spacing:.12em;text-transform:uppercase;margin-top:3px">Night {n} · {day}</div>
   <div style="font-weight:700;font-size:15px;text-transform:uppercase">{E(city)}</div>
   <div style="font-size:12px;color:#5a534a">{E(venue)}</div>
   <div style="font-size:12px;margin-top:4px">{crowd:,} · {money(gate)}</div>
   <div style="font-size:12px">Card {cr}</div>
  </div>
  <div><div class="a" style="font-size:22px;line-height:1;text-transform:uppercase;margin-bottom:4px">{E(head)}</div>
   <div style="font-size:12.8px;line-height:1.45">{E(body)}</div></div></div>'''

pages.append(f'''<div class="page inner">
 {band('The Road · Nights 1–5 · July 4–13', "Summer Crush '91", 'The Road, Part 1', '激闘の旅路')}
 <div style="margin-top:14px;display:flex;flex-direction:column">{''.join(night(i) for i in range(1, 6))}</div>
 {foot(5)}
</div>''')
pages.append(f'''<div class="page inner">
 {band('The Road · Nights 6–10 · July 14–29', "Summer Crush '91", 'The Road, Part 2', '両国への道')}
 <div style="margin-top:14px;display:flex;flex-direction:column">{''.join(night(i) for i in range(6, 11))}</div>
 {foot(6)}
</div>''')

# ================= PAGE 7: THE STORIES =================
def item(title, body, pic=''):
    return f'''<div style="break-inside:avoid;margin:0 0 12px">{pic}<div class="a" style="font-size:22px;line-height:1;text-transform:uppercase;margin:8px 0 4px">{title}</div><div style="font-size:12.6px;line-height:1.44">{body}</div></div>'''
kaw = f'''<figure style="margin:0"><img src="img/kawada_crop.jpg" alt="Toshiaki Kawada" style="width:100%;height:270px;object-fit:cover;object-position:50% 25%;display:block;border:2px solid {INK}"><figcaption class="c" style="font-size:12px;line-height:1.25;margin-top:4px"><b>Toshiaki Kawada</b> · free to sign in August</figcaption></figure>'''
pages.append(f'''<div class="page inner">
 {band('Around the tour', 'The stories', 'Who Stood Out', '夏の主役たち')}
 <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:22px;margin-top:16px">
  <div>
  {item('Bigelow belongs', f'Bam Bam Bigelow lost the match of the summer to Chōshu on opening night, *****, and signed with New Japan before he left the building. He beat Kirchner, Keith Hart, Hiro Saito, Tarzan Goto and Osamu Kido on the way to Sumo Hall, where he pressed Scott Norton over his head and finished him with Greetings from Asbury Park. He goes into the G1 in the A Block.', '<figure style="margin:0"><img src="img/bigelow.jpg" alt="Bam Bam Bigelow" style="width:100%;height:200px;object-fit:cover;object-position:50% 20%;display:block;border:2px solid #16130F"><figcaption class="c" style="font-size:12px;line-height:1.25;margin-top:4px"><b>Bam Bam Bigelow</b> · G1 A Block</figcaption></figure>')}
  {item('Kim Duk, 8–1', 'Kim Duk was on the winning side every night for eight straight, including the 56-minute eight-man in Niigata and sleeper wins over Kobayashi, Kimura and Kirchner. Fujinami ended it at Sumo Hall with a dragon suplex. A veteran with that record is a name to watch in the fall.', '<figure style="margin:0"><img src="img/kimduk.jpg" alt="Kim Duk" style="width:100%;height:150px;object-fit:cover;object-position:50% 25%;display:block;border:2px solid #16130F"><figcaption class="c" style="font-size:12px;line-height:1.25;margin-top:4px"><b>Kim Duk</b> · eight straight, then Fujinami</figcaption></figure>')}
  </div><div>
  {item('The champions and the Samoans', 'Samu and Kokina beat the IWGP champion\'s team in 2:26 in Nagoya, and with Afa in their corner they chased Hirata and Hashimoto for three weeks. Hirata took a beating in Hiroshima and Hashimoto offered them the belts in Abashiri. At Sumo Hall, with no Afa, the champions kept them with Hashimoto\'s DDT.', '<figure style="margin:0"><div style="display:grid;grid-template-columns:1fr 1fr;gap:6px"><img src="img/samoans.jpg" alt="The Samoans" style="width:100%;height:160px;object-fit:cover;object-position:40% 20%;display:block;border:2px solid #16130F"><img src="img/hirata_hashimoto.jpg" alt="Junji Hirata and Shinya Hashimoto" style="width:100%;height:160px;object-fit:cover;object-position:50% 30%;display:block;border:2px solid #16130F"></div><figcaption class="c" style="font-size:12px;line-height:1.25;margin-top:4px"><b>The Samoans</b>, and the men they chased: <b>Hirata &amp; Hashimoto</b></figcaption></figure>')}
  {item('No answer for Aoyagi and Goto', 'Masashi Aoyagi and Tarzan Goto fought all over the tour, and their Texas Death match in Sendai was supposed to end it. It went 16:05 to a draw, ****1/4. Goto worked his last New Japan date at Sumo Hall and goes to FMW full time.')}
  {item('Halme and Tenzan', 'Tony Halme lost his first five matches of the tour and shoved referee Tiger Hattori in Fukuoka. In Sendai he made Hiroyoshi Tenzan pass out in a backbreaker. Tenzan, back in the opener, had the match of the night in Fukuoka and Morioka and pinned Patera with the Mountain Bomb at Sumo Hall.')}
  </div><div>
  {item('Kawada watch', 'Toshiaki Kawada walked out of All Japan in July and can\'t sign anywhere until August. He has said nothing about where he goes next, and New Japan isn\'t saying either. The rumor that he ends up here won\'t go away.', kaw)}
  {item('The young lions', 'Michiyoshi Ohara and Osamu Nishimura made their debuts in the Sumo Hall opener, and New Japan signed two more young lions on July 25. The dojo is full again.')}
  </div>
 </div>
 {foot(7)}
</div>''')

# ================= PAGE 8: THE NUMBERS AND THE G1 =================
rows = ''.join(f'''<tr style="border-bottom:1px solid #d9d2c4"><td style="padding:4px 4px">{n}</td><td>{d}</td><td><b>{E(c)}</b> · {E(v)}</td><td style="text-align:right">{cr_:,}</td><td style="text-align:right">{money(g)}</td><td style="text-align:center;padding-left:8px">{r}</td></tr>'''
               for n, d, _, c, v, cr_, g, r, _m in NIGHTS)
best = [('*****', 'Chōshu vs. Bigelow, IWGP', 'Korakuen 7/4'), ('****3/4', 'Eight-man, 55:59', 'Niigata 7/5'), ('****3/4', 'Chōshu vs. Chono, IWGP', 'Sumo Hall 7/30'),
        ('****1/4', 'Honaga & Duk vs. Hase & Gaylord', 'Osaka 7/6'), ('****1/4', 'Koshinaka & Kobayashi vs. Keith Hart & Patera', 'Osaka 7/6'),
        ('****1/4', 'Aoyagi vs. Goto, Texas Death', 'Sendai 7/22'), ('****1/4', 'Hamada vs. Mando Guerrero', 'Sendai 7/22'),
        ('****', 'Kido & Kimura vs. Blazer & Pegasus Kid', 'Nagoya 7/10'), ('****', 'Mutoh & Chono vs. Fujinami & Koshinaka', 'Hiroshima 7/14'),
        ('****', 'Liger vs. El Samurai, IWGP Junior', 'Sumo Hall 7/30'), ('****', 'Mutoh vs. Inoki', 'Sumo Hall 7/30')]
best_html = ''.join(f'<div class="kv" style="border-bottom:1px solid #3a352f;padding:2px 0"><span><b style="color:{YEL}">{s}</b> {E(m)}</span><span>{w}</span></div>' for s, m, w in best)
blk = lambda names: ''.join(f'<div class="a" style="font-size:25px;line-height:1.08;text-transform:uppercase">{x}</div>' for x in names)
pages.append(f'''<div class="page inner">
 {band('Eleven nights · July 4–30, 1991', 'The numbers', 'The Tour by the Numbers', '総決算')}
 <div style="display:grid;grid-template-columns:1.45fr 1fr;gap:22px;margin-top:16px">
  <div>
   <table style="font-family:'Cond',sans-serif;font-stretch:82%;font-size:12.5px">
    <tr style="border-bottom:2px solid {INK};text-transform:uppercase;letter-spacing:.08em;font-weight:700"><td>#</td><td>Date</td><td>City · venue</td><td style="text-align:right">Fans</td><td style="text-align:right">Gate</td><td style="text-align:center;padding-left:8px">Card</td></tr>
    {rows}
    <tr style="border-top:2px solid {INK};font-weight:700"><td></td><td></td><td>Summer Crush '91</td><td style="text-align:right">{FANS:,}</td><td style="text-align:right">{money(GATE)}</td><td></td></tr>
   </table>
   <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:12px;text-align:center">
    <div style="border:2px solid {INK};padding:6px"><div class="a" style="font-size:30px;color:{ACC}">{FANS:,}</div><div class="c" style="font-size:12px;letter-spacing:.12em;text-transform:uppercase">fans</div></div>
    <div style="border:2px solid {INK};padding:6px"><div class="a" style="font-size:30px;color:{ACC}">{money(GATE)}</div><div class="c" style="font-size:12px;letter-spacing:.12em;text-transform:uppercase">in gates</div></div>
    <div style="border:2px solid {INK};padding:6px"><div class="a" style="font-size:30px;color:{ACC}">3</div><div class="c" style="font-size:12px;letter-spacing:.12em;text-transform:uppercase">sellouts</div></div>
   </div>
   <div class="rule" style="margin-top:12px"><div class="h">The champions after the tour</div>
    <div class="kv"><span><b>IWGP Heavyweight</b> · Riki Chōshu</span><span>d. Bigelow, Rotunda, Chono</span></div>
    <div class="kv"><span><b>IWGP Tag</b> · Hirata &amp; Hashimoto</span><span>won 7/5 · 2 defenses</span></div>
    <div class="kv"><span><b>IWGP Junior</b> · Jushin Liger</span><span>d. El Samurai twice</span></div>
   </div>
  </div>
  <div class="box" style="align-self:start"><div class="h">Four stars and up</div><div class="rows" style="font-size:12px;gap:2px">{best_html}</div></div>
 </div>
 <div style="margin:14px -60px -40px;background:{BLK};color:#fff;padding:16px 60px 40px;flex-grow:1;display:flex;flex-direction:column">
  <div style="display:flex;justify-content:space-between;align-items:flex-end">
   <div><div class="c" style="font-size:13px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:{YEL}">Next · August 7 Nagoya · August 9–11 Ryōgoku Kokugikan</div>
   <div class="a" style="font-size:54px;line-height:.95;text-transform:uppercase">The First G1 Climax</div></div>
   <div class="jp" aria-hidden="true" style="font-size:36px;white-space:nowrap;color:#fff;-webkit-text-stroke:7px {ACC};paint-order:stroke fill">G1クライマックス</div>
  </div>
  <div style="display:grid;grid-template-columns:1fr 1fr 1.2fr;gap:22px;margin-top:12px">
   <div style="border-top:4px solid {YEL};padding-top:6px"><div class="c" style="font-size:13px;font-weight:700;letter-spacing:.18em;color:{YEL}">A BLOCK</div>{blk(['Masahiro Chono', 'Sting', 'Bam Bam Bigelow', 'Riki Chōshu'])}</div>
   <div style="border-top:4px solid {YEL};padding-top:6px"><div class="c" style="font-size:13px;font-weight:700;letter-spacing:.18em;color:{YEL}">B BLOCK</div>{blk(['Keiji Mutoh', 'Big Van Vader', 'Scott Norton', 'Tatsumi Fujinami'])}</div>
   <div style="font-size:13px;line-height:1.45">Chōshu announced the field from the ring at Sumo Hall with the belt on his shoulder. He's in the A Block, with the title not at stake, alongside the man he just beat and the man who just arrived. His words to Chono: <i>"Win it, and come get me again."</i></div>
  </div>
  <div class="foot" style="color:#fff;margin-top:auto;padding-bottom:0"><span class="pn">08</span><span>Summer Crush '91 · Tour Special · Weekly Report</span></div>
 </div>
</div>''')

doc = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Weekly Report · Summer Crush '91 Tour Special</title><style>{CSS}</style></head><body>{''.join(pages)}</body></html>'''
pathlib.Path('/home/claude/sc91/MAG_SC91.html').write_text(doc)
print('pages', len(pages), 'fans', FANS, 'gate', GATE)
