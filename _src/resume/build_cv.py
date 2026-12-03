import base64,html
F='node_modules/@fontsource-variable/'
b=lambda p:base64.b64encode(open(F+p,'rb').read()).decode()
fonts=''.join('@font-face{font-family:"%s";font-weight:%d;font-style:normal;src:url(data:font/woff2;base64,%s) format("woff2")}\n'%(fam,w,base64.b64encode(open('node_modules/@fontsource/%s/files/%s-latin-%d-normal.woff2'%(d,d,w),'rb').read()).decode()) for fam,d,ws in (("Literata","literata",(600,)),("Roboto","roboto",(400,500,700))) for w in ws)
css='''
@page{size:A4;margin:0}
*{box-sizing:border-box}
:root{--bg:#fff;--ink:#000;--mute:#404040;--rule:#BDBDBD;--acc:#000;--band:#fff}
html,body{margin:0;background:var(--bg);color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font:400 9.4pt/1.46 "Roboto",sans-serif}
.page{width:210mm;height:297mm;padding:12mm 16mm 12mm;position:relative;overflow:hidden;page-break-after:always}
.page:last-child{page-break-after:auto}
a{color:inherit;text-decoration:none}
header.top{display:flex;justify-content:space-between;align-items:flex-end;gap:10mm;padding-bottom:3.5mm}
h1{font:600 33pt/1 "Literata",serif;letter-spacing:-.025em;margin:0}
.role{color:var(--acc);font-weight:500;font-size:11pt;margin:3mm 0 0}
.squig{display:block;width:62mm;height:4mm;margin-top:2.2mm;overflow:visible}
.squig path{fill:none;stroke:var(--acc);stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.contact{text-align:right;font-size:8.6pt;line-height:1.65;color:var(--mute)}
.contact b{font-weight:500;color:var(--ink)}
.contact a{color:var(--acc)}
.lab{font-size:7.4pt;letter-spacing:.13em;text-transform:uppercase;font-weight:600;color:var(--acc);display:flex;align-items:center;gap:3mm;margin:0 0 4mm}
.lab::after{content:"";flex:1;border-top:1px solid var(--rule)}
section{margin-top:5mm}
.about{border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);padding:4.2mm 0;margin-top:2mm}
.about p{margin:0 0 2.2mm}.about p:last-child{margin:0}
.about .lede{font:italic 700 10.5pt/1.42 "Roboto",sans-serif;color:var(--ink);margin-bottom:3mm}
.about p+p{color:var(--ink)}
.job{display:grid;grid-template-columns:27mm 1fr;gap:0 6mm;margin:0 0 3.6mm;break-inside:avoid}
.when{padding-top:.6mm;color:var(--mute);font-size:8.3pt;line-height:1.45}
.when b{display:block;color:var(--ink);font-weight:600;font-size:8.8pt}
.job h3{font:600 12.4pt/1.2 "Literata",serif;letter-spacing:-.01em;margin:0}
.job h3 span{font:400 9.6pt "Roboto",sans-serif;color:var(--mute);letter-spacing:0;margin-left:1.6mm}
.job p{margin:1.4mm 0 0}
.job ul{margin:1.4mm 0 0;padding:0;list-style:none}
.job li{position:relative;padding-left:4mm;margin:.5mm 0}
.job li::before{content:"";position:absolute;left:0;top:2.4mm;width:1.8mm;border-top:1.5px solid var(--acc)}
.res{margin:2mm 0 0;font-size:8.8pt}
.res b{font-weight:600}
.tools{margin:1.8mm 0 0;font-size:8.1pt;color:var(--mute)}
.tools b{font-weight:600;color:var(--ink)}
.more .job{margin-bottom:3mm}
.more .job h3{font-size:11pt}
.cols{display:grid;grid-template-columns:2fr .9fr;gap:8mm}
.cols dl{columns:2;column-gap:6mm}
.cols dl div{break-inside:avoid;margin:0 0 2.6mm}
.cols dl{margin:0}
.cols dt{font-weight:600;font-size:8.6pt}
.cols dd{margin:0;color:var(--mute);font-size:8.6pt;line-height:1.5}
.small{font-size:8.6pt;color:var(--mute);margin:0 0 2.2mm}
.small b{color:var(--ink);font-weight:600}
.folio{position:absolute;left:16mm;right:16mm;bottom:7mm;display:flex;justify-content:space-between;font-size:7.4pt;color:var(--mute);border-top:1px solid var(--rule);padding-top:2mm}
'''
def job(when,loc,co,role,body,res=None,tools=None):
    r=f'<p class="res"><b>Results</b>&nbsp; {" &middot; ".join(res)}</p>' if res else ''
    t=f'<p class="tools"><b>Tools</b>&nbsp; {tools}</p>' if tools else ''
    return f'<article class="job"><div class="when"><b>{when}</b>{loc}</div><div><h3>{co}<span>{role}</span></h3>{body}{r}{t}</div></article>'
sq='<svg class="squig" viewBox="0 0 248 16" preserveAspectRatio="none" aria-hidden="true"><path d="M2 9C40 4 86 12 130 7C170 3 212 10 246 5"/></svg>'
P1=f'''<div class="page">
<header class="top"><div><h1>Vianney Postic</h1><p class="role">Staff Product Designer &middot; Retail media, B2B SaaS, enterprise tools</p></div>
<div class="contact"><b>Bordeaux, France</b><br><a href="mailto:hello@vianneypostic.com">hello@vianneypostic.com</a><br><a href="https://vianneypostic.com">vianneypostic.com</a><br><a href="https://www.linkedin.com/in/vianneypostic/">linkedin.com/in/vianneypostic</a></div></header>
<section><h2 class="lab">Experience</h2>
{job("2023 &ndash; 2026","Remote","Equativ (ex-Kamino Retail)","Staff Product Designer","<p>Led product design on a next-generation retail media platform.</p>",None,"Figma, ZeroHeight, MixPanel, Pendo, Jira, Confluence, Cursor, Claude, Subframe")}
{job("2021 &ndash; 2023","Bordeaux","Nfinite","Senior Product Designer","<p>Led one of two product squads at Nfinite, a B2B SaaS leader in virtual product photography, through its scale-up after a $150M Series B. The customer base moved from local retailers to Amazon and Walmart, and the product had to keep pace under demanding OKRs.</p><ul><li>Completely overhauled the design system to support that shift.</li><li>Led two projects end to end, from ideation to dev implementation, in three four-week sprints.</li></ul>",["&minus;58% design iteration time","&minus;42% UI-related QA tickets","&times;3.5 templates delivered per day (2 to 7)","&minus;68% handling time per scene template"],"Figma, Protopie, ZeroHeight, Amplitude")}
{job("2018 &ndash; 2021","Remote, Singapore","Halza","Lead Product Designer","<p>Contracted by Singapore-based Halza to overhaul its medical data management app, then led product design through three versions of the product.</p><ul><li>Refocused the product toward social media while redesigning how user data is managed and entered.</li><li>Built the working relationship with the dev team on Xamarin, plus a design system and UX methods that sped up delivery and raised user satisfaction.</li><li>Introduced lean practices (epics, sprints, Trello).</li></ul>",["0.8M &rarr; 3.8M users".replace("&rarr;","to"),"+78% customer acquisition"],"Figma, Protopie, Trello, atomic design")}
{job("2017","11 months, freelance","Sculpteo","Senior Product Designer","<p>Redesigned the buying and delivery journey for the European leader in B2B 3D printing and introduced a subscription-based rewards experience for premium users.</p><ul><li>Ran four months of user testing and built a standing pool of test users.</li><li>Laid the foundations of a design system and UX methods for the future product team, and introduced the dev team to lean practices (sprints, epics).</li></ul>",["+73% average basket","+17% conversion into premium or rewards"],"Figma, Hotjar, Google Analytics")}
{job("2016","8 months","La Poste Groupe","Senior Product Designer","<p>Designed m@vieRH, the digitalization of management processes for the French postal service.</p><ul><li>Set up the UX foundation and ran weekly prototype reviews with senior leadership, which led to a streamlined internal process and better weekly delivery rates.</li><li>Designed the multi-user, multi-permission model for 6+ hierarchy levels and their cross-requirements.</li></ul>",["95% user satisfaction in internal tests"],"Sketch, Marvel, card sorting, personas")}
</section>
<div class="folio"><span>Vianney Postic</span><span>1 / 2</span></div></div>'''
P2=f'''<div class="page"><section style="margin-top:0"><h2 class="lab">Experience, continued</h2>
{job("2015 &ndash; 2016","Freelance","PROVA","Senior Product Designer","<p>Redesigned the 2001 website and iconography of the world leader in vanilla and cocoa aroma extraction.</p><ul><li>Integrated a database of 500+ customers and subsidiaries using the Google Maps API and a contact form.</li><li>Established a design system that drove further client conversion.</li></ul>",["+43% customer retention"],"Figma, future workshops, card sorting, personas")}
</section>
<section><h2 class="lab">Earlier and ongoing consulting</h2><div class="more">
{job("2010 &ndash; now","","Freelance product consultant","","<p>Clients include HSBC, Armani, ApprendreLaPhoto (France&rsquo;s leading photography website) and Propal (redesign of the Journal du CNRS website). Portfolio available on request.</p>")}
{job("2013 &ndash; 2021","","Bonnegueule","Product consultant","<p>Eight years, on and off, advising France&rsquo;s leading men&rsquo;s fashion blog (now a brand) on brand identity, website UI and editorial content. 13% customer retention on email operations, plus improvements to design and e-shop usability.</p>")}
{job("2015","","Happn","Product designer","<p>Answered a tender to revamp the app and reworked the matching profile layout to increase conversion. Parts were integrated into the 2016 overhaul.</p>")}
</div></section>
<section><div class="cols"><div><h2 class="lab">Skills</h2><dl>
<div><dt>Design and prototyping</dt><dd>Figma, Sketch, Adobe Creative Suite, Protopie, ZeroHeight (design systems), atomic design</dd></div>
<div><dt>Research and methods</dt><dd>User interviews, card sorting, personas, experience maps, heuristic evaluation, double diamond, future workshops, PICTIVE, whiteboarding</dd></div>
<div><dt>Analytics</dt><dd>Amplitude, MixPanel, Pendo, Hotjar, Google Analytics</dd></div>
<div><dt>Delivery</dt><dd>Scrum, Jira, Confluence, Trello</dd></div>
<div><dt>AI and code</dt><dd>Claude, Cursor, Subframe; HTML/CSS and React at a working level</dd></div></dl></div>
<div><h2 class="lab">Languages</h2><p class="small"><b>French, English</b><br>Native or fluent</p><p class="small"><b>Spanish, Italian</b><br>Basic</p>
<h2 class="lab" style="margin-top:6mm">Education</h2><p class="small"><b>Rubika</b><br>Master 1 in Game Design, 2010</p><p class="small"><b>Lyc&eacute;e Henri IV</b><br>&Eacute;cole des Chartes preparatory class, 2006</p></div></div></section>
<div class="folio"><span>Vianney Postic</span><span>2 / 2</span></div></div>'''
open('cv.html','w',encoding='utf-8').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Vianney Postic, Staff Product Designer</title><style>{fonts}{css}</style></head><body>{P1}{P2}</body></html>')
