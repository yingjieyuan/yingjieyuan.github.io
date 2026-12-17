#!/usr/bin/env python3
"""Generates the static pages from one shared layout. Run: python3 build.py"""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
EMAIL = 'yingjie.yuan@rug.nl'
NAV = [('bio', 'bio.html', 'Bio'), ('research', 'research.html', 'Research'), ('practice', 'practice.html', 'Practice'),
       ('education', 'education.html', 'Education'), ('personal', 'personal.html', 'Personal')]
CREDIT = 'Photo: Yingjie Yuan'
SEARCH = ('A personal academic homepage for an organizational behavior researcher in a slim dark cyberpunk style, with an black-and-white '
          'photograph of hillside steps behind faint scanlines. Visitors move between bio, research, practice, education and personal '
          'pages, filter publications, explore a co-author network and open a photo lightbox. It resembles a sci-fi HUD crossed with a faculty profile.')

HEADJS = '''<script>try{var st=localStorage.getItem("yy-style3")||"hud";document.getElementById(st==="hud"?"hud":"mono").disabled=false;document.documentElement.dataset.style=st}catch(e){document.getElementById("mono").disabled=false}</script>'''
SWITCH = '''<a class="fab" href="mailto:yingjie.yuan@rug.nl"><img src="img/profile.jpg" alt=""><span>Email me</span></a>
<script>{const ck=document.getElementById("clock");const tick=()=>{try{ck.textContent="GRN[NL] "+new Date().toLocaleTimeString("en-US",{hour:"numeric",minute:"2-digit",timeZone:"Europe/Amsterdam"})}catch(e){}};tick();setInterval(tick,20000)}</script>'''

FONTJS = ''

def page(key, title, desc, hero, body, scripts=''):
    nav = ''.join(f'<li><a data-p="{k}" href="{h}">{t}</a></li>' for k, h, t in NAV)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{SEARCH}">
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Doto:wght@800&family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
<link rel="stylesheet" href="css/hud.css">
{FONTJS}
<!--HEADI18N-->

</head>
<body data-page="{key}">
<a class="skip" href="#main">Skip to content</a>
<nav class="top" aria-label="Main"><div class="wrap">
  <a class="me" href="index.html">Yingjie Yuan</a>
  <ul>{nav}</ul>
  <!--LANGSW-->
  <span class="clock" id="clock" aria-hidden="true"></span>
</div></nav>
{hero}
<main id="main">
{body}
</main>
<footer><div class="wrap">© <span id="yr">2026</span> Yingjie Yuan · University of Groningen · <a href="mailto:{EMAIL}">{EMAIL}</a><br>
Photos: Yingjie Yuan. Painting on the Personal page: Alida Pott (De Ploeg), <i>Boomgaard Blauwborgje</i> (1920), Groninger Museum, public domain via <a href="https://commons.wikimedia.org/wiki/File:Boomgaard_Blauwborgje.jpg">Wikimedia Commons</a>.</div></footer>
<script src="js/data.js"></script>
<script src="js/site.js"></script>
{SWITCH}
{scripts}
</body>
</html>
'''

def subhero(h1, intro):
    return f'''<header class="hero sub"><img class="bg" src="img/personal/p2.jpg" alt="">
<div class="wrap"><h1 class="dot" data-decipher>{h1}</h1></div>
<div class="wrap"><p class="credit">{CREDIT}</p></div></header>'''

ARROW = '<span aria-hidden="true">→</span>'

# ---------------- HOME ----------------
home_hero = f'''<header class="hero home"><img class="bg" src="img/personal/p2.jpg" alt="">
<figure class="sculpt" id="sculpture" role="img" aria-label="A slowly turning 3D sculpture of black blocks, one yellow, that drift apart and then rebuild a tower together"></figure>
<div class="wrap">
  <img class="pf" src="img/profile.jpg" alt="Portrait of Yingjie Yuan">
  <div>
    <h1 data-decipher>Yingjie Yuan</h1>
    <p class="role">Assistant Professor, <b>Human Resource Management &amp; Organizational Behavior</b>, Faculty of Economics and Business, University of Groningen.</p>
    <p class="typed" aria-live="off"><span class="sr-hide" aria-hidden="true">&gt; </span><span id="typed">team creativity</span><span class="cur" aria-hidden="true"></span></p>
    <div class="btns">
      <a class="btn" href="research.html">Publications</a>
      <a class="btn ghost" href="files/Yingjie-Yuan-CV.pdf">CV (PDF)</a>
      <a class="btn ghost" href="https://scholar.google.com/citations?user=kdv9SDcAAAAJ&amp;hl=en">Google Scholar</a>
      <a class="btn ghost" href="https://orcid.org/0000-0002-9438-2526">ORCID</a>
      <a class="btn ghost" href="https://www.rug.nl/staff/yingjie.yuan">University page</a>
    </div>
  </div>
</div>
<div class="mhero" aria-hidden="false">
  <p class="m-intro">Assistant professor of HRM &amp; organizational behavior at the University of Groningen. I study how teams coordinate for creativity and change.</p>
  <p class="m-meta">[PhD Erasmus University Rotterdam]<br>[Coordination for creativity and change]<br>[Field + experimental studies]</p>
  <p class="m-name" aria-hidden="true"><span>Yingjie</span><span>Yuan</span></p>
  <a class="m-card" href="bio.html"><span class="m-row"><span>Profile</span><span>[2026]</span></span><img src="img/profile.jpg" alt="Portrait of Yingjie Yuan"><span class="m-row"><span>[Read bio]</span><span>↗</span></span></a>
  <a class="m-scroll" href="#main">Scroll ↓</a>
</div>
<div class="wrap"><p class="credit">{CREDIT}</p></div></header>'''
panels = [('k-y', 'research.html', 'Research', 'Coordination for creativity and change: key people in teams, idea selection and voice, rituals, and new forms of work.', 'Publications and co-author network'),
          ('k-c', 'practice.html', 'Practice', 'Research findings turned into videos and short pieces for practitioners across fields.', 'Videos and blog posts'),
          ('k-m', 'education.html', 'Education', 'Bachelor, master and research master courses in HRM, teams and innovation.', 'Courses by level'),
          ('k-v', 'personal.html', 'Personal', 'Places, light and a few things seen along the way.', 'Photographs')]
home_body = f'''<section class="band"><div class="wrap">
  <div class="sh"><h2>Index</h2><span class="meta">04 sections</span></div>
  <nav class="panels" aria-label="Sections">{''.join(f'<a class="panel hud {k} rv" href="{h}"><span class="idx">[0{i+1}]</span><h2>{t}</h2><p>{p}</p><span class="go"><span>{g}</span>{ARROW}</span></a>' for i,(k,h,t,p,g) in enumerate(panels))}</nav>
  <div class="stats">
    <div class="stat hud rv"><b data-count="249">249</b><span>Citations on Google Scholar</span></div>
    <div class="stat hud rv"><b data-count="7">7</b><span>h-index</span></div>
    <div class="stat hud rv"><b data-count="9">9</b><span>Peer-reviewed articles</span></div>
    <div class="stat hud rv"><b data-count="6">6</b><span>Blog posts for practice</span></div>
  </div>
  <p class="mute" style="font-size:12.5px;margin:8px 0 0">Citation figures as of December 2026.</p>
</div></section>
<section class="band" style="padding-top:0"><div class="wrap about">
  <div class="rv">
    <h2>Hello</h2>
    <p>Thank you for visiting my page. I am an Assistant Professor in the Department of Human Resource Management &amp; Organizational Behavior at the University of Groningen, and my research theme is coordination for creativity and change: how teams coordinate their members’ contributions so that these turn into creativity and change in organizations.</p>
    <p>I conduct field studies and laboratory and field experiments, using social network analysis, multilevel modeling, meta-analysis and scale development.</p>
    <div class="btns"><a class="btn ghost" href="bio.html">Read my full bio</a><a class="btn ghost" href="files/Yingjie-Yuan-CV.pdf">Download my CV (PDF)</a></div>
  </div>
  <aside class="side rv contact" style="border-top:0">
    <h3 style="margin-top:0">Contact</h3>
    <a class="mail" href="mailto:{EMAIL}">{EMAIL}</a>
    <div class="btns"><button class="btn ghost" data-copy="{EMAIL}">Copy email</button></div>
  </aside>
</div></section>'''
home_js = '''<script>
{
const words=['team creativity','idea selection','star performers','rituals at work and home','hybrid work','human leadership of AI teams'].map(w=>tr(w));
const el=document.getElementById('typed');
if(!matchMedia('(prefers-reduced-motion: reduce)').matches){
  let w=0,i=words[0].length,del=true;
  const loop=()=>{const s=words[w];
    if(del){i--;if(i<=0){del=false;w=(w+1)%words.length}}
    else{i++;if(i>=words[w].length){del=true;el.textContent=words[w];return setTimeout(loop,1800)}}
    el.textContent=words[w].slice(0,Math.max(0,i));setTimeout(loop,del?35:70)};
  setTimeout(loop,2200);
}
}
</script>'''

# ---------------- BIO ----------------
bio_body = f'''<section class="band"><div class="wrap about">
  <div class="rv">
    <div class="sh"><h2>Biography</h2><span class="meta">Groningen, NL</span></div>
    <p>I am an Assistant Professor in the Department of Human Resource Management &amp; Organizational Behavior, Faculty of Economics and Business, at the University of Groningen, the Netherlands. I joined in 2016 and have been Assistant Professor 1 (UD1) since October 2019. I am also a FEBRI Fellow in the Organizational Behavior program. I obtained my Ph.D. in Organizational Behavior from Erasmus University Rotterdam, the Netherlands, and spent a spring as a visiting scholar at Penn State University.</p>
    <p>My research theme is coordination for creativity and change in organizations. I examine how teams coordinate their members’ contributions for creativity and change-oriented behavior and outcomes, at the individual and the team level and across the boundary between work and home. The work has four connected strands: coordination via key players in team structures, such as creative stars, central leaders and idea owners; the social processes through which ideas and voice become visible and get selected, including information sharing of external ideas; coordination mechanisms and the conditions under which they work, such as creative process engagement differentiation as a way for teams to coordinate under time constraints, and rituals that carry from family to work; and coordination in new forms of work, from visibility in hybrid work to human leadership of teams of AI agents.</p>
    <p>I use field studies, laboratory and field experiments, social network analysis, meta-analysis, multilevel analysis and scale development.</p>
    <ul class="chips" aria-label="Research interests"><li class="chip">Team creativity</li><li class="chip">Star performers &amp; central leaders</li><li class="chip">Idea selection</li><li class="chip">Voice</li><li class="chip">Rituals at work and home</li><li class="chip">Hybrid work</li><li class="chip">Human leadership of AI teams</li></ul>
  </div>
  <aside class="side rv"><h3 style="margin-top:0">Contact</h3><a class="mail" href="mailto:{EMAIL}" style="font-size:20px">{EMAIL}</a>
  <h3>Profiles</h3><p style="margin:0;font-size:14.5px"><a href="https://www.rug.nl/staff/yingjie.yuan">University of Groningen</a><br><a href="https://research.rug.nl/en/persons/yingjie-yuan/">Research portal</a><br><a href="https://scholar.google.com/citations?user=kdv9SDcAAAAJ&amp;hl=en">Google Scholar</a><br><a href="https://orcid.org/0000-0002-9438-2526">ORCID</a><br><a href="https://nl.linkedin.com/pub/yingjie-yuan/28/296/92">LinkedIn</a></p>
  <h3>CV</h3><div class="btns" style="margin-top:6px"><a class="btn ghost" href="files/Yingjie-Yuan-CV.pdf">Download CV (PDF)</a></div><p class="mute" style="font-size:13px;margin:8px 0 0">December 2026</p></aside>
</div></section>
<section class="band" style="padding-top:0"><div class="wrap two">
  <div class="rv">
    <h2>Path</h2>
    <div class="tools" role="group" aria-label="Filter timeline"><button class="chip" aria-pressed="true" data-f="all">All</button><button class="chip" aria-pressed="false" data-f="work">Positions</button><button class="chip" aria-pressed="false" data-f="edu">Education</button></div>
    <ol class="tl" id="tl"></ol>
  </div>
  <div class="rv">
    <h2>Service</h2>
    <ul class="list" style="margin-top:16px">
      <li><span>Principal investigator, NWO Open Competition XS project<small>2026 to 2027</small></span></li>
      <li><span>Member, Faculty Assessment Committee, Faculty of Economics and Business<small>2024 to present</small></span></li>
      <li><span>Coordinator, UD/UHD meetings, Department of HRM &amp; OB<small>2025 to present</small></span></li>
      <li><span>Coordinator, Master internship program, MSc HRM<small>2016 to 2022, 2023 to present</small></span></li>
      <li><span>Member, award committee, Organizational Behavior Division, Academy of Management<small>2025</small></span></li>
      <li><span>Secretary, master graduation ceremonies, Faculty of Economics and Business<small>2017 to present</small></span></li>
      <li><span>Member, Faculty Council, Faculty of Economics and Business<small>2019 to 2021</small></span></li>
      <li><span>Coordinator, CONINC interdisciplinary research center, University of Groningen<small>2016 to 2020</small></span></li>
      <li><span>Vice-chair, Research Lab committee, Faculty of Economics and Business, University of Groningen<small>2017 to 2019</small></span></li>
      <li><span>Member, PhD defense committees<small>University of Groningen (2020, 2023) · Fudan University (2021)</small></span></li>
      <li><span>Ad hoc reviewer<small>Journal of Management · Journal of Organizational Behavior · Organizational Behavior and Human Decision Processes · Journal of Occupational and Organizational Psychology · Human Relations · Applied Psychology: An International Review · Group &amp; Organization Management · Group Processes &amp; Intergroup Relations · Journal of Managerial Psychology · Journal of Cross-Cultural Psychology · Thinking Skills and Creativity · PLOS ONE · and others</small></span></li>
      <li><span>Conference reviewer<small>Academy of Management (2010 to present) · INGRoup (2014 to present) · IACMR (2010 to present)</small></span></li>
      <li><span>PhD Student Representative, IACMR<small>2013 to 2015</small></span></li>
    </ul>
    <h3>Memberships</h3>
    <ul class="list">
      <li><span>Academy of Management, OB and MOC divisions<small>Since 2014</small></span></li>
      <li><span>INSNA, International Network for Social Network Analysis<small>Since 2015</small></span></li>
      <li><span>INGRoup, Interdisciplinary Network for Group Research<small>Since 2015</small></span></li>
    </ul>
  </div>
</div></section>
<section class="band" style="padding-top:0"><div class="wrap two">
  <div class="rv">
    <h2>Grants</h2>
    <ul class="list" style="margin-top:16px">
      <li><span>NWO Open Competition SSH XS, sole applicant and principal investigator<small>Human leadership of multi-agent AI teams for creative problem-solving · 2026 to 2027</small></span><span class="ev">2026</span></li>
      <li><span>FEB starting grant, University of Groningen<small>Funds a four-year PhD position</small></span><span class="ev">2023</span></li>
      <li><span>Team member, National Natural Science Foundation of China project<small>2017 to 2018</small></span><span class="ev">2017</span></li>
      <li><span>Travel grant, Erasmus Trust Fund<small>Research visit to Penn State University</small></span><span class="ev">2014</span></li>
    </ul>
  </div>
  <div class="rv">
    <h2>Awards</h2>
    <ul class="list" style="margin-top:16px">
      <li><span>Best Paper Proceedings, Academy of Management Annual Meeting, and nominee for the Best Paper Award, Managerial and Organizational Cognition Division<small>Yuan &amp; Nijstad, Whose ideas get selected?</small></span><span class="ev">2025</span></li>
      <li><span>Best Paper Proceedings, Academy of Management Annual Meeting, and Best Dissertation-Based Paper Award, Organizational Behavior Division, awarded to my PhD student Cheng Chen<small>Chen, Yuan, Berger &amp; Nijstad, The benefits of redundancy</small></span><span class="ev">2024</span></li>
      <li><span>Top Cited Article, Wiley, Journal of Occupational and Organizational Psychology<small>Yuan, Humphrey &amp; van Knippenberg (2022)</small></span><span class="ev">2024</span></li>
      <li><span>Editor Commendation, Journal of Business and Psychology<small>Yuan &amp; van Knippenberg (2022), one of 13 papers selected from about 1,000 submissions</small></span><span class="ev">2022</span></li>
      <li><span>Among the most-read articles of the British Psychological Society<small>Yuan, Humphrey &amp; van Knippenberg (2022)</small></span><span class="ev">2022</span></li>
      <li><span>Top Talent Program, Erasmus University Rotterdam</span><span class="ev">2015</span></li>
    </ul>
  </div>
</div></section>'''
bio_js = '''<script>
{
const T=[['work','2019 to present','Assistant Professor 1 (UD1), HRM & OB','University of Groningen, the Netherlands'],
 ['work','2021 to present','FEBRI Fellow (OB)','University of Groningen, the Netherlands'],
 ['work','2016 to 2019','Assistant Professor of HRM & OB','University of Groningen, the Netherlands'],
 ['edu','2012 to 2017','Ph.D., Organizational Behavior','Erasmus University Rotterdam, the Netherlands'],
 ['edu','April to June 2015','Visiting scholar','Penn State University, United States'],
 ['edu','2012','Summer School in Social Science Data Analysis','University of Essex, United Kingdom'],
 ['edu','2008 to 2010','M.Sc., Organizational Behavior','Renmin University of China'],
 ['edu','Fall 2006','Exchange program','Singapore Management University, Singapore'],
 ['edu','2004 to 2008','B.S., Information Science and Information Systems (minor Economics)','Wuhan University, China']];
const tl=document.getElementById('tl');
const draw=f=>{tl.innerHTML=T.filter(t=>f==='all'||t[0]===f).map(t=>`<li><div class="when">${esc(tr(t[1]))}</div><div class="what">${esc(tr(t[2]))}</div><div class="mute">${esc(tr(t[3]))}</div></li>`).join('')};
document.querySelectorAll('[data-f]').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('[data-f]').forEach(x=>x.setAttribute('aria-pressed',x===b));draw(b.dataset.f)}));
draw('all');
}
</script>'''

# ---------------- RESEARCH ----------------
res_body = '''<section class="band"><div class="wrap">
  <div class="two">
    <div class="rv">
      <h2>Co-author network</h2>
      <p class="mute" style="margin:6px 0 0;font-size:14.5px">Each dot is a co-author; size shows shared papers. Inner ring: repeat co-authors. Hover a dot, or click it to show only the papers you wrote together.</p>
      <div class="net hud" id="net"><canvas id="cv" aria-hidden="true"></canvas><span class="lbl" id="nl">Showing all co-authors</span></div>
    </div>
    <div class="rv">
      <h2>Output by year</h2>
      <p class="mute" style="margin:6px 0 0;font-size:14.5px">Click a bar to show that year.</p>
      <div class="hist" id="hist" role="group" aria-label="Filter by year"></div><div class="hlab" id="hlab"></div>
      <h3>Interests</h3>
      <p class="mute" style="margin:6px 0 0;font-size:14.5px">Coordination for creativity and change.</p>
      <ul class="chips"><li class="chip">Team creativity</li><li class="chip">Star performers</li><li class="chip">Idea selection</li><li class="chip">Voice</li><li class="chip">Rituals at work and home</li><li class="chip">Hybrid work</li><li class="chip">Human leadership of AI teams</li><li class="chip">Social networks</li></ul>
      <p class="mute" style="font-size:14px;margin-top:16px"><a href="https://scholar.google.com/citations?user=kdv9SDcAAAAJ&amp;hl=en">Google Scholar</a> · <a href="https://research.rug.nl/en/persons/yingjie-yuan/">Research portal</a> · <a href="https://orcid.org/0000-0002-9438-2526">ORCID</a></p>
    </div>
  </div>
  <div class="sh" style="margin-top:44px"><h2>Publications</h2><span class="meta">2009 – Today</span></div>
  <div class="tools">
    <div role="group" aria-label="Filter by type" style="display:flex;flex-wrap:wrap;gap:6px" id="types"></div>
    <label style="flex:1 1 220px;display:flex"><span class="skip">Search publications</span><input id="q" type="search" placeholder="Search title, co-author or journal" aria-label="Search publications"></label>
  </div>
  <p class="count" id="count" aria-live="polite"></p>
  <ul class="pubs" id="pubs"></ul>
</div></section>'''
res_js = r'''<script>
{
const TY={arts:tr('Journal article'),chaps:tr('Book chapter'),confs:tr('Conference'),early:tr('Earlier work')};
const all=[];for(const k of Object.keys(TY))for(const p of window[k])all.push({k,y:p[0],a:p[1],t:p[2],v:p[3],x:p[4],d:p[5]});
const st={k:'all',y:null,q:'',who:null};
const typesEl=document.getElementById('types');
typesEl.innerHTML=[['all',tr('All')],...Object.entries(TY)].map(([k,l])=>`<button class="chip" data-k="${k}" aria-pressed="${k==='all'}">${l}</button>`).join('');
typesEl.addEventListener('click',e=>{const b=e.target.closest('[data-k]');if(!b)return;st.k=b.dataset.k;typesEl.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));render()});
document.getElementById('q').addEventListener('input',e=>{st.q=e.target.value.toLowerCase();render()});
const apa=p=>`${p.a?p.a+' ':''}(${p.y}). ${p.t} ${p.v}${p.x?', '+p.x:'.'}${p.d?' https://doi.org/'+p.d:''}`;
const fmtA=a=>esc(a).replace(/Yuan, Y\./g,'<b>Yuan, Y.</b>');
function render(){
  const L=all.filter(p=>(st.k==='all'||p.k===st.k)&&(st.y===null||p.y===st.y)&&(!st.who||p.a.includes(st.who))&&(!st.q||(p.a+p.t+p.v).toLowerCase().includes(st.q)));
  document.getElementById('pubs').innerHTML=L.map((p,i)=>`<li><span class="yr">${p.y}</span><span>${p.a?fmtA(p.a)+' ':''}<span class="t">${esc(p.t)}</span> <span class="v">${esc(p.v)}</span>${p.x?', '+esc(p.x):'.'} ${p.d?`<a class="doi" href="https://doi.org/${esc(p.d)}">doi:${esc(p.d)}</a>`:''}${p.d&&(window.videos||[]).some(v=>v.doi===p.d)?` <a class="doi" href="practice.html#vids">▶ ${tr('Watch the video')}</a>`:''}<button class="cite" data-i="${all.indexOf(p)}">${tr('Copy citation')}</button></span><span class="tag">${TY[p.k]}</span></li>`).join('')||`<li><span></span><span class="mute">${tr('No publications match. Clear the search or filters.')}</span></li>`;
  const parts=[st.k!=='all'?TY[st.k]:'',st.y?String(st.y):'',st.who?tr('with {0}',st.who):'',st.q?'“'+st.q+'”':''].filter(Boolean);
  document.getElementById('count').innerHTML=`${tr('{0} of {1} items',L.length,all.length)}${parts.length?' · '+esc(parts.join(' · '))+' · <a href="#" id="clr">'+tr('clear filters')+'</a>':''}`;
  const c=document.getElementById('clr');if(c)c.onclick=e=>{e.preventDefault();st.k='all';st.y=null;st.q='';st.who=null;document.getElementById('q').value='';typesEl.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.k==='all'));drawHist();render();document.getElementById('nl').textContent=tr('Showing all co-authors');window.__clrSel&&__clrSel()};
}
document.getElementById('pubs').addEventListener('click',async e=>{const b=e.target.closest('.cite');if(!b)return;try{await navigator.clipboard.writeText(apa(all[+b.dataset.i]));toast(tr('Citation copied'))}catch(err){toast(tr('Copy not allowed here'))}});
/* histogram */
const ys=all.map(p=>p.y),y0=Math.min(...ys),y1=Math.max(...ys),H=document.getElementById('hist');
function drawHist(){const cnt={};ys.forEach(y=>cnt[y]=(cnt[y]||0)+1);const mx=Math.max(...Object.values(cnt));
  let h='';for(let y=y0;y<=y1;y++){const n=cnt[y]||0;h+=`<button style="height:${n?Math.max(8,n/mx*100):4}%" ${n?'':'disabled'} data-y="${y}" aria-pressed="${st.y===y}" title="${tr(n===1?'{0}: 1 item':'{0}: {1} items',y,n)}" aria-label="${tr(n===1?'{0}: 1 item':'{0}: {1} items',y,n)}"></button>`}H.innerHTML=h;
  document.getElementById('hlab').innerHTML=`<span>${y0}</span><span>${y1}</span>`}
H.addEventListener('click',e=>{const b=e.target.closest('[data-y]');if(!b||b.disabled)return;const y=+b.dataset.y;st.y=st.y===y?null:y;drawHist();render()});
drawHist();render();
/* co-author network */
const splitA=a=>a.replace(/&/g,',').split(/,\s*(?=[A-Z][a-z]|van |Van |De )/).map(s=>s.trim().replace(/,$/,'')).filter(s=>s.length>1);
const nodes=new Map(),edges=new Map();
for(const p of all){if(!p.a)continue;const au=[...new Set(splitA(p.a))];
  for(const n of au){const key=n.toLowerCase().replace(/^van /,'').replace(/^(\w[\w ]*?), (\w).*$/,'$1 $2');if(!nodes.has(key))nodes.set(key,{name:n,c:0});nodes.get(key).c++}
  for(let i=0;i<au.length;i++)for(let j=i+1;j<au.length;j++){const k=[au[i],au[j]].map(s=>s.toLowerCase().replace(/^van /,'').replace(/^(\w[\w ]*?), (\w).*$/,'$1 $2')).sort().join('|');edges.set(k,(edges.get(k)||0)+1)}}
const N=[...nodes.entries()].map(([k,v],i)=>({k,...v,me:k==='yuan y',x:Math.cos(i)*120,y:Math.sin(i)*120,vx:0,vy:0}));
const idx=Object.fromEntries(N.map((n,i)=>[n.k,i]));
const E=[...edges.entries()].map(([k,w])=>{const [a,b]=k.split('|');return{a:idx[a],b:idx[b],w}}).filter(e=>e.a!=null&&e.b!=null);
const cv=document.getElementById('cv'),ctx=cv.getContext('2d');let W=0,Hh=0,hov=null,sel=null,ph=0;window.__clrSel=()=>{sel=null};
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const me=N.find(n=>n.me),co=N.filter(n=>!n.me).sort((a,b)=>b.c-a.c||a.name.localeCompare(b.name));
co.forEach((n,i)=>{n.ring=n.c>1?0:1;});
const r0=co.filter(n=>n.ring===0),r1=co.filter(n=>n.ring===1);
r0.forEach((n,i)=>n.ang=-Math.PI/2+i/r0.length*Math.PI*2);
r1.forEach((n,i)=>n.ang=-Math.PI/2+(i+.5)/r1.length*Math.PI*2);
function size(){const r=cv.getBoundingClientRect(),d=devicePixelRatio||1;W=r.width;Hh=r.height;cv.width=W*d;cv.height=Hh*d;ctx.setTransform(d,0,0,d,0,0)}
function place(){const cx=W/2,cy=Hh/2,R=Math.min(W*.3,Hh*.42);me.px=cx;me.py=cy;
  for(const n of co){const rr=(n.ring?R:R*.5)+Math.sin(ph+n.ang*3)*3;n.px=cx+Math.cos(n.ang)*rr*(W>Hh?1.12:1);n.py=cy+Math.sin(n.ang)*rr}}
const R=n=>n.me?10:3.5+n.c*2;
const C={};const rc=()=>{const g=getComputedStyle(document.documentElement);C.acc=g.getPropertyValue('--m').trim()||'#d71f2b';C.ink=g.getPropertyValue('--head').trim()||'#0a0a0a';C.mute=g.getPropertyValue('--mute').trim()||'#5e5e5e'};rc();addEventListener('themechange',()=>{rc();draw()});
function draw(){if(!W)return;place();ctx.clearRect(0,0,W,Hh);const act=hov||sel;
  for(const e of E){const a=N[e.a],b=N[e.b],on=act&&(a===act||b===act);if(act&&!on)ctx.globalAlpha=.25;ctx.strokeStyle=on?C.ink:(a.me||b.me)?C.ink+'55':C.acc+'33';ctx.lineWidth=on?1.6:Math.min(3,e.w*.9);ctx.beginPath();ctx.moveTo(a.px,a.py);
    if(a.me||b.me)ctx.lineTo(b.px,b.py);else ctx.quadraticCurveTo(me.px,me.py,b.px,b.py);ctx.stroke();ctx.globalAlpha=1}
  ctx.font='12px Geist, system-ui, sans-serif';ctx.textBaseline='middle';
  for(const n of N){const on=n===act;ctx.beginPath();ctx.arc(n.px,n.py,R(n),0,7);ctx.fillStyle=n.me?C.acc:on?C.acc+'33':'#ffffff';ctx.shadowColor=C.acc;ctx.shadowBlur=n.me||on?14:0;ctx.fill();ctx.shadowBlur=0;ctx.strokeStyle=n.me?C.acc:C.ink;ctx.lineWidth=1.2;ctx.stroke();
    const right=n.me||Math.cos(n.ang)>=0;ctx.textAlign=n.me?'center':right?'left':'right';ctx.fillStyle=on||n.me?C.ink:C.mute;
    if(n.me)ctx.fillText(n.name,n.px,n.py+22);else if(W>420||on||n.c>1)ctx.fillText(n.name,n.px+(right?R(n)+5:-R(n)-5),n.py)}}
const ro=new ResizeObserver(()=>{size();draw()});ro.observe(cv);
function loop(){ph+=.01;draw();requestAnimationFrame(loop)}
size();if(RM)draw();else loop();
const pick=e=>{const r=cv.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;let best=null,bd=1e9;for(const n of N){const d=Math.hypot(n.px-x,n.py-y);if(d<bd&&d<R(n)+14){bd=d;best=n}}return best};
cv.addEventListener('pointermove',e=>{hov=pick(e);cv.style.cursor=hov?'pointer':'default';if(RM)draw()});
cv.addEventListener('click',e=>{const p=pick(e);if(!p)return;sel=p.me||sel===p?null:p;st.who=sel?sel.name:null;document.getElementById('nl').textContent=sel?tr('Papers with {0} ({1}) · click again to clear',sel.name,sel.c):tr('Showing all co-authors');render();if(RM)draw()});
cv.addEventListener('pointerleave',()=>{hov=null;if(RM)draw()});
}
</script>'''

# ---------------- PRACTICE ----------------
prac_body = '''<section class="band"><div class="wrap">
  <div class="sh rv"><h2>Research in motion</h2><span class="meta">Videos · 2026</span></div>
  <p class="mute" style="margin:6px 0 0;font-size:14.5px;max-width:66ch">Short videos that turn findings into implications for practitioners in different fields. Pick a domain to see what a study means for your work.</p>
  <div class="tools" role="group" aria-label="Filter videos by domain" id="doms"></div>
  <div class="posts" id="vids"></div>
  <div class="sh rv" style="margin-top:48px"><h2>Writing for practice</h2><span class="meta">2017 – 2021</span></div>
  <div class="tools" role="group" aria-label="Filter by topic" id="topics"></div>
  <p class="count" id="pc" aria-live="polite"></p>
  <div class="posts" id="posts"></div>
</div></section>'''
prac_js = '''<script>
{
const TAG=[['Teams'],['Leadership','Teams'],['Leadership'],['Teams','Star performers'],['Networking'],['Networking']];
const P=posts.map((p,i)=>({d:p[0],q:p[1],u:BLOG+p[2],tags:TAG[i]}));
const topics=['All','Teams','Leadership','Networking','Star performers'];
const tEl=document.getElementById('topics');
tEl.innerHTML=topics.map(t=>`<button class="chip" aria-pressed="${t==='All'}" data-t="${t}">${tr(t)}</button>`).join('');
const K=['k-c','k-m','k-y','k-v'];
document.getElementById('posts').innerHTML=P.map((p,i)=>`<a class="post hud rv ${K[i%4]}" href="${esc(p.u)}" data-tags="${p.tags.join('|')}"><span class="ph" aria-hidden="true">${esc(tr(p.tags[0]))}</span><span class="d">${esc(p.d?tr(p.d):tr('HRM & OB blog'))} · ${p.tags.map(tr).join(', ')}</span><span class="q">${esc(p.q)}</span><span class="r"><span>${tr('Read on the blog')}</span><span class="dots" aria-hidden="true">●●●</span></span></a>`).join('');
reveal();
const show=t=>{let n=0;document.querySelectorAll('.post').forEach(a=>{const on=t==='All'||a.dataset.tags.split('|').includes(t);a.hidden=!on;if(on){n++;a.classList.add('in')}});document.getElementById('pc').textContent=tr('{0} of {1} posts',n,P.length)};
tEl.addEventListener('click',e=>{const b=e.target.closest('[data-t]');if(!b)return;tEl.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));show(b.dataset.t)});
show('All');
/* videos */
const V=window.videos||[],D=window.videoDomains||[];
const dEl=document.getElementById('doms'),vEl=document.getElementById('vids');
const doms=['All',...new Set([...V.map(v=>v.domain),...D])];
dEl.innerHTML=doms.map(d=>`<button class="chip" aria-pressed="${d==='All'}" data-d="${esc(d)}">${esc(tr(d))}</button>`).join('');
const R=['/nl/','/zh/'].some(x=>location.pathname.includes(x))?'../':'';
const card=(v,i)=>`<article class="post hud ${K[i%4]}${v.featured?' vfeat':''}" style="padding:0;overflow:hidden">${v.src?`<video controls playsinline preload="metadata" ${v.poster?`poster="${esc(R+v.poster)}"`:''} style="width:100%;aspect-ratio:16/9;background:#000;display:block"><source src="${esc(R+v.src)}" type="video/mp4"></video>`:`<a href="${esc(v.url||'#')}" style="display:grid;place-items:center;aspect-ratio:16/9;background:#0a0a0a;color:#ffffff;text-decoration:none;font:600 15px 'Chakra Petch',sans-serif">▶ ${tr('Watch')}</a>`}<div class="vtxt" style="padding:14px 16px;display:flex;flex-direction:column;gap:6px"><span class="d">${esc(tr(v.domain))}${v.length?' · '+esc(v.length):''}</span><span class="q">${esc(v.title)}</span>${v.finding?`<span class="mute" style="font-size:14px">${esc(v.finding)}</span>`:''}${v.paper?`<span class="mute" style="font-size:13px">${tr('Based on')} ${esc(v.paper)}${v.doi?` · <a href="https://doi.org/${esc(v.doi)}">doi:${esc(v.doi)}</a>`:''}</span>`:''}</div></article>`;
const soon=d=>`<article class="post hud k-v" style="border-style:dashed"><span class="ph" aria-hidden="true">${tr('Coming soon')}</span><span class="d">${d==='All'?tr('Coming soon'):tr('{0} · coming soon',esc(tr(d)))}</span><span class="q">${d==='All'?tr('The first videos are in production'):tr('Videos for {0} are on the way',esc(tr(d).toLowerCase()))}</span><span class="mute" style="font-size:14px">${tr('Each video takes one finding, such as how teams select ideas or why stars help or hurt, and shows what it means in a specific field.')}</span></article>`;
const showV=d=>{const L=V.filter(v=>d==='All'||v.domain===d);vEl.innerHTML=L.length?L.map(card).join(''):soon(d)};
dEl.addEventListener('click',e=>{const b=e.target.closest('[data-d]');if(!b)return;dEl.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));showV(b.dataset.d)});
showV('All');
}
</script>'''

# ---------------- EDUCATION ----------------
levels = [('k-y', 'Bachelor', ['Human resource management', 'Work design', 'Creative problem solving'],
           [('Human Resource Management for BE', 'EBB065A05'), ('Human Resource Management for B&amp;M', 'EBB617B05'),
            ('Creative Problem Solving, Honours College', '2023 – 2026'), ('Work Organization and Job Design', 'from 2026')]),
          ('k-c', 'Master', ['Organizational behavior', 'Team processes', 'Research skills'],
           [('Advanced Organizational Behavior', 'MSc HRM'), ('Research Paper for Pre-MSc HRM', 'EBS013B05')]),
          ('k-m', 'Research master', ['Behavioral science', 'Innovation', 'Research design'],
           [('Advanced Behavioral Science in Management', 'EBM769D05'), ('Managing Innovation', 'EBM182A05')])]
lvl_html = ''.join(f'''<article class="hud {k} rv" style="padding:18px">
  <h2 style="font-size:22px;color:var(--k2)">{name}</h2>
  <ul class="chips" aria-label="{name} keywords">{''.join(f'<li class="chip">{w}</li>' for w in kw)}</ul>
  <ul class="list" style="margin-top:14px">{''.join(f'<li><span>{c}</span><span class="ev">{code}</span></li>' for c, code in cs)}</ul>
</article>''' for k, name, kw, cs in levels)
edu_body = f'''<section class="band"><div class="wrap">
  <div class="sh rv"><h2>Courses</h2><span class="meta">University of Groningen · 2016 – Today</span></div>
  <div class="panels" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))">{lvl_html}</div>
  <div class="two" style="margin-top:40px">
    <div class="rv"><h2>Supervision</h2>
      <h3>PhD students</h3>
      <ul class="list" style="margin-top:10px">
        <li><span>Yi Qu, promoter and daily supervisor<small>Working from home, managerial visibility and gender equality in careers · since 2024</small></span><span class="ev">Current</span></li>
        <li><span>Dr. Cheng Chen, with Prof. dr. Bernard Nijstad<small>Defended 2025 · now Lecturer, Newcastle Business School, University of Newcastle, Australia</small></span><span class="ev">2025</span></li>
        <li><span>Dr. Suqing Wu, with Prof. dr. Bernard Nijstad<small>Defended 2021 · now Assistant Professor, Zhejiang University, China</small></span><span class="ev">2021</span></li>
      </ul>
      <h3>Master students</h3>
      <ul class="list" style="margin-top:10px"><li><span>Master theses, MSc HRM<small>2016 to present</small></span></li><li><span>Master internships, MSc HRM<small>Program coordinator</small></span></li></ul>
      <p class="mute" style="font-size:14px;margin-top:14px">University Teaching Qualification (UTQ), 2018.</p></div>
    <div class="rv"><h2>Earlier teaching</h2><p class="mute" style="margin:6px 0 0;font-size:14.5px">Erasmus University Rotterdam, 2013 to 2015</p>
      <ul class="list" style="margin-top:10px">
        <li><span>Building Healthy Organizations for Optimal Human Performance<small>Master</small></span></li>
        <li><span>Applied Statistics with SPSS<small>Master</small></span></li>
        <li><span>Organizational Behavior, workshops<small>Bachelor</small></span></li>
        <li><span>Human Resource Management, team negotiation workshop<small>Bachelor</small></span></li>
      </ul></div>
  </div>
</div></section>'''

# ---------------- PERSONAL ----------------
pers_body = '''<section class="band"><div class="wrap">
  <div class="gal" id="gal"></div>
  <dialog class="lb" id="lb" aria-label="Photo viewer"><div class="bar"><button id="lp" aria-label="Previous photo">←</button><span id="li" class="mute" style="font-size:13px"></span><button id="ln" aria-label="Next photo">→</button><button id="lx" aria-label="Close">✕</button></div><img id="lim" alt=""></dialog>
  <div class="plate rv">
    <img src="img/art/pott-blauwborgje.jpg" alt="Expressionist painting of an orchard: dark winding tree trunks among blocks of bright green, blue and violet foliage, with a pink post and a gate">
    <div><h2>A painting from my campus</h2>
      <p>This painting is by Alida Pott (1888 to 1931), a member of De Ploeg, the Groningen artists' circle that brought expressionism to the northern Netherlands. She painted the orchard at Blauwborgje, on the north side of the city, next to what is now the Zernike campus, where I work.</p>
      <p class="mute" style="font-size:14px"><i>Boomgaard Blauwborgje</i> (Orchard at Blauwborgje), 1920. Oil on board, Groninger Museum. <a href="https://commons.wikimedia.org/wiki/File:Boomgaard_Blauwborgje.jpg">Public domain, via Wikimedia Commons</a>.</p></div>
  </div>
</div></section>'''
pers_js = '''<script>
{
const n=6,g=document.getElementById('gal'),lb=document.getElementById('lb'),im=document.getElementById('lim');let cur=0;
g.innerHTML=Array.from({length:n},(_,i)=>`<button class="rv" data-i="${i}" aria-label="${tr('Open photo {0} of {1}',i+1,n)}"><img src="img/personal/p${i+1}.jpg" alt="${tr('Personal photograph {0}',i+1)}" loading="lazy"></button>`).join('');reveal();
const show=i=>{cur=(i+n)%n;im.src=`img/personal/p${cur+1}.jpg`;im.alt=tr('Personal photograph {0}',cur+1);document.getElementById('li').textContent=`${cur+1} / ${n}`};
g.addEventListener('click',e=>{const b=e.target.closest('[data-i]');if(!b)return;show(+b.dataset.i);lb.showModal()});
document.getElementById('lp').onclick=()=>show(cur-1);document.getElementById('ln').onclick=()=>show(cur+1);document.getElementById('lx').onclick=()=>lb.close();
lb.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')show(cur-1);if(e.key==='ArrowRight')show(cur+1)});
lb.addEventListener('click',e=>{if(e.target===lb)lb.close()});
}
</script>'''

DESC = 'Yingjie Yuan, Assistant Professor of HRM & Organizational Behavior at the University of Groningen.'
pages = {
 'index.html': page('home', 'Yingjie Yuan', DESC, home_hero, home_body, home_js+'\n<script src="js/vendor/three.min.js"></script>\n<script src="js/sculpture.js"></script>'),
 'bio.html': page('bio', 'Bio · Yingjie Yuan', DESC, subhero('Bio', 'Who I am, where I trained, and how I serve the field.'), bio_body, bio_js),
 'research.html': page('research', 'Research · Yingjie Yuan', DESC, subhero('Research', 'Team creativity, social networks, team information processing, star performers and idea selection. My name is in bold.'), res_body, res_js),
 'practice.html': page('practice', 'Practice · Yingjie Yuan', DESC, subhero('Practice', 'What the research means at work: short videos for practitioners in different fields, and pieces written for the HRM &amp; OB blog of the University of Groningen.'), prac_body, prac_js),
 'education.html': page('education', 'Education · Yingjie Yuan', DESC, subhero('Education', 'Teaching by level: what each level is about, then the courses and their codes.'), edu_body),
 'personal.html': page('personal', 'Personal · Yingjie Yuan', DESC, subhero('Personal', 'Places, light and a few things seen along the way. Click a photo to enlarge it.'), pers_body, pers_js),
}
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import i18n
# ---- search engines: canonical + hreflang links, structured data, sitemap, robots ----
import json
SITE = 'https://yingjieyuan.github.io/'
HREFLANG = {'en': 'en', 'nl': 'nl', 'zh': 'zh-CN'}
def url(lang, name):
    return SITE + ('' if lang == 'en' else lang + '/') + ('' if name == 'index.html' else name)
PERSON = {
 '@context': 'https://schema.org', '@type': 'Person', 'name': 'Yingjie Yuan', 'url': SITE,
 'image': SITE + 'img/profile.jpg', 'email': 'mailto:' + EMAIL,
 'jobTitle': 'Assistant Professor of HRM & Organizational Behavior',
 'worksFor': {'@type': 'CollegeOrUniversity', 'name': 'University of Groningen', 'url': 'https://www.rug.nl/',
              'department': {'@type': 'Organization', 'name': 'Faculty of Economics and Business'}},
 'knowsAbout': ['Team creativity', 'Social networks', 'Organizational behavior', 'Human resource management'],
 'sameAs': ['https://www.rug.nl/staff/yingjie.yuan', 'https://research.rug.nl/en/persons/yingjie-yuan/',
            'https://scholar.google.com/citations?user=kdv9SDcAAAAJ', 'https://orcid.org/0000-0002-9438-2526',
            'https://nl.linkedin.com/pub/yingjie-yuan/28/296/92'],
}
def seo(html, lang, name):
    head = f'<link rel="canonical" href="{url(lang, name)}">\n'
    head += ''.join(f'<link rel="alternate" hreflang="{HREFLANG[l]}" href="{url(l, name)}">\n' for l in HREFLANG)
    head += f'<link rel="alternate" hreflang="x-default" href="{url("en", name)}">\n'
    if name == 'index.html':
        head += '<script type="application/ld+json">' + json.dumps(PERSON, ensure_ascii=False) + '</script>\n'
    assert html.count('</head>') == 1
    return html.replace('</head>', head + '</head>')
for name, html in pages.items():
    (ROOT / name).write_text(seo(i18n.localize(html, 'en', name), 'en', name))
    for lang in i18n.LANGS:
        (ROOT / lang).mkdir(exist_ok=True)
        (ROOT / lang / name).write_text(seo(i18n.localize(html, lang, name), lang, name))
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
for name in pages:
    for lang in HREFLANG:
        sm += f'<url><loc>{url(lang, name)}</loc>' + ''.join(f'<xhtml:link rel="alternate" hreflang="{HREFLANG[l]}" href="{url(l, name)}"/>' for l in HREFLANG) + '</url>\n'
(ROOT / 'sitemap.xml').write_text(sm + '</urlset>\n')
(ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n')
i18n.check(pages)
print('built', list(pages), 'in', ['en'] + i18n.LANGS)
