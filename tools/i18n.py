"""Translations for the Dutch (nl) and Chinese (zh) versions of the site.

English is the primary language: tools/build.py writes the English pages to the
repository root and the translated pages to nl/ and zh/.

Two kinds of text are translated here:
  PAGE  exact snippets of the English HTML, replaced in the generated page;
  JS    strings shown by the page scripts, looked up with tr() in the browser.

To change a translation, edit it below and run: python3 tools/build.py
A snippet that no longer matches the English page is reported when you build.
"""
import json
import re

LANGS = ['nl', 'zh']
HTML_LANG = {'en': 'en', 'nl': 'nl', 'zh': 'zh-CN'}
LABEL = {'en': 'EN', 'nl': 'NL', 'zh': '中文'}
NAMES = {'en': 'English', 'nl': 'Nederlands', 'zh': '简体中文'}

# ---------------------------------------------------------------- page text
# (English, Dutch, Chinese). Longer snippets are replaced first.
PAGE = [
 # layout
 ('>Skip to content<', '>Naar de inhoud<', '>跳到正文<'),
 ('aria-label="Main"', 'aria-label="Hoofdmenu"', 'aria-label="主菜单"'),
 ('data-p="bio" href="bio.html">Bio<', 'data-p="bio" href="bio.html">Bio<', 'data-p="bio" href="bio.html">简介<'),
 ('href="research.html">Research<', 'href="research.html">Onderzoek<', 'href="research.html">研究<'),
 ('href="practice.html">Practice<', 'href="practice.html">Praktijk<', 'href="practice.html">实践<'),
 ('href="education.html">Education<', 'href="education.html">Onderwijs<', 'href="education.html">教学<'),
 ('href="personal.html">Personal<', 'href="personal.html">Persoonlijk<', 'href="personal.html">个人<'),
 ('Yingjie Yuan · University of Groningen · <a', 'Yingjie Yuan · Rijksuniversiteit Groningen · <a', 'Yingjie Yuan · 格罗宁根大学 · <a'),
 ('Photos: Yingjie Yuan. Painting on the Personal page: Alida Pott (De Ploeg), <i>Boomgaard Blauwborgje</i> (1920), Groninger Museum, public domain via ',
  "Foto's: Yingjie Yuan. Schilderij op de pagina Persoonlijk: Alida Pott (De Ploeg), <i>Boomgaard Blauwborgje</i> (1920), Groninger Museum, publiek domein via ",
  '照片：Yingjie Yuan。“个人”页面的画作：Alida Pott（De Ploeg 画派），<i>Boomgaard Blauwborgje</i>（1920），格罗宁根博物馆，公有领域，来自 '),
 ('<meta name="description" content="Yingjie Yuan, Assistant Professor of HRM & Organizational Behavior at the University of Groningen.">',
  '<meta name="description" content="Yingjie Yuan, universitair docent HRM & Organisatiegedrag aan de Rijksuniversiteit Groningen.">',
  '<meta name="description" content="Yingjie Yuan，格罗宁根大学人力资源管理与组织行为学助理教授。">'),
 ('<title>Bio · Yingjie Yuan</title>', '<title>Bio · Yingjie Yuan</title>', '<title>简介 · Yingjie Yuan</title>'),
 ('<title>Research · Yingjie Yuan</title>', '<title>Onderzoek · Yingjie Yuan</title>', '<title>研究 · Yingjie Yuan</title>'),
 ('<title>Practice · Yingjie Yuan</title>', '<title>Praktijk · Yingjie Yuan</title>', '<title>实践 · Yingjie Yuan</title>'),
 ('<title>Education · Yingjie Yuan</title>', '<title>Onderwijs · Yingjie Yuan</title>', '<title>教学 · Yingjie Yuan</title>'),
 ('<title>Personal · Yingjie Yuan</title>', '<title>Persoonlijk · Yingjie Yuan</title>', '<title>个人 · Yingjie Yuan</title>'),

 # home
 ('aria-label="A slowly turning 3D sculpture of black blocks, one yellow, that drift apart and then rebuild a tower together"',
  'aria-label="Een langzaam draaiende 3D-sculptuur van zwarte blokken, één geel, die uit elkaar drijven en samen weer een toren bouwen"',
  'aria-label="缓缓旋转的三维雕塑：几块黑色积木和一块黄色积木先散开，再一起重新搭成一座塔"'),
 ('alt="Portrait of Yingjie Yuan"', 'alt="Portret van Yingjie Yuan"', 'alt="Yingjie Yuan 的肖像"'),
 ('<p class="role">Assistant Professor, <b>Human Resource Management &amp; Organizational Behavior</b>, Faculty of Economics and Business, University of Groningen.</p>',
  '<p class="role">Universitair docent, <b>Human Resource Management &amp; Organisatiegedrag</b>, Faculteit Economie en Bedrijfskunde, Rijksuniversiteit Groningen.</p>',
  '<p class="role">助理教授，<b>人力资源管理与组织行为学系</b>，格罗宁根大学经济与商学院。</p>'),
 ('<span id="typed">team creativity</span>', '<span id="typed">teamcreativiteit</span>', '<span id="typed">团队创造力</span>'),
 ('<a class="btn" href="research.html">Publications</a>', '<a class="btn" href="research.html">Publicaties</a>', '<a class="btn" href="research.html">发表论文</a>'),
 ('">University page</a>', '">Universiteitspagina</a>', '">大学主页</a>'),
 ('<h2>Practice</h2><p>Research findings turned into videos and short pieces for practitioners across fields.</p><span class="go"><span>Videos and blog posts</span>',
  "<h2>Praktijk</h2><p>Onderzoeksresultaten vertaald naar video's en korte stukken voor professionals in verschillende sectoren.</p><span class=\"go\"><span>Video's en blogs</span>",
  '<h2>实践</h2><p>把研究发现转化为视频和短文，面向各个领域的从业者。</p><span class="go"><span>视频与博客文章</span>'),
 ('<h2>Education</h2><p>Bachelor, master and research master courses in HRM, teams and innovation.</p><span class="go"><span>Courses by level</span>',
  '<h2>Onderwijs</h2><p>Bachelor-, master- en researchmastervakken over HRM, teams en innovatie.</p><span class="go"><span>Vakken per niveau</span>',
  '<h2>教学</h2><p>本科、硕士和研究型硕士课程，涵盖人力资源管理、团队与创新。</p><span class="go"><span>按层次列出的课程</span>'),
 ('<h2>Personal</h2><p>Places, light and a few things seen along the way.</p><span class="go"><span>Photographs</span>',
  "<h2>Persoonlijk</h2><p>Plekken, licht en een paar dingen die ik onderweg zag.</p><span class=\"go\"><span>Foto's</span>",
  '<h2>个人</h2><p>一些地方、光影，以及路上看到的风景。</p><span class="go"><span>摄影</span>'),
 ('aria-label="Sections"', 'aria-label="Onderdelen"', 'aria-label="栏目"'),
 ('<h2>Index</h2><span class="meta">04 sections</span>', '<h2>Index</h2><span class="meta">04 onderdelen</span>', '<h2>目录</h2><span class="meta">04 个栏目</span>'),
 ('<span>Citations on Google Scholar</span>', '<span>Citaties op Google Scholar</span>', '<span>Google Scholar 引用次数</span>'),
 ('<span>h-index</span>', '<span>h-index</span>', '<span>h 指数</span>'),
 ('<span>Blog posts for practice</span>', '<span>Blogs voor de praktijk</span>', '<span>面向实践的博客文章</span>'),
 ('>Citation figures as of December 2026.<', '>Citatiecijfers per december 2026.<', '>引用数据截至 2026 年 12 月。<'),
 ('<h2>Hello</h2>', '<h2>Hallo</h2>', '<h2>你好</h2>'),
 ('>Read my full bio<', '>Lees mijn volledige bio<', '>阅读完整简介<'),
 ('<h3 style="margin-top:0">Contact</h3>', '<h3 style="margin-top:0">Contact</h3>', '<h3 style="margin-top:0">联系方式</h3>'),
 ('>Copy email<', '>Kopieer e-mailadres<', '>复制邮箱<'),

 # ---- December 2026 CV update
 ('<a class="btn ghost" href="files/Yingjie-Yuan-CV.pdf">CV (PDF)</a>', '<a class="btn ghost" href="files/Yingjie-Yuan-CV.pdf">CV (pdf)</a>', '<a class="btn ghost" href="files/Yingjie-Yuan-CV.pdf">简历（PDF）</a>'),
 ('>Download my CV (PDF)<', '>Download mijn cv (pdf)<', '>下载我的简历（PDF）<'),
 ('>Download CV (PDF)<', '>Download cv (pdf)<', '>下载简历（PDF）<'),
 ('<h3>CV</h3>', '<h3>Cv</h3>', '<h3>简历</h3>'),
 ('<p class="mute" style="font-size:13px;margin:8px 0 0">December 2026</p>', '<p class="mute" style="font-size:13px;margin:8px 0 0">December 2026</p>', '<p class="mute" style="font-size:13px;margin:8px 0 0">2026 年 12 月</p>'),
 ('<p class="m-intro">Assistant professor of HRM &amp; organizational behavior at the University of Groningen. I study how teams coordinate for creativity and change.</p>',
  '<p class="m-intro">Universitair docent HRM &amp; organisatiegedrag aan de Rijksuniversiteit Groningen. Ik onderzoek hoe teams samenwerken voor creativiteit en verandering.</p>',
  '<p class="m-intro">格罗宁根大学人力资源管理与组织行为学助理教授。我研究团队如何协调合作，以实现创造力与变革。</p>'),
 ('[PhD Erasmus University Rotterdam]<br>[Coordination for creativity and change]<br>[Field + experimental studies]',
  '[Promotie Erasmus Universiteit Rotterdam]<br>[Coördinatie voor creativiteit en verandering]<br>[Veld- en experimenteel onderzoek]',
  '[鹿特丹伊拉斯谟大学博士]<br>[为创造力与变革而协调]<br>[实地研究 + 实验研究]'),
 ('<h2>Research</h2><p>Coordination for creativity and change: key people in teams, idea selection and voice, rituals, and new forms of work.</p><span class="go"><span>Publications and co-author network</span>',
  '<h2>Onderzoek</h2><p>Coördinatie voor creativiteit en verandering: sleutelfiguren in teams, ideeselectie en voice, rituelen, en nieuwe vormen van werk.</p><span class="go"><span>Publicaties en co-auteursnetwerk</span>',
  '<h2>研究</h2><p>为创造力与变革而协调：团队中的关键人物、创意筛选与建言、仪式，以及新的工作形式。</p><span class="go"><span>发表论文与合作者网络</span>'),
 ('<span>Peer-reviewed articles</span>', '<span>Peer-reviewed artikelen</span>', '<span>同行评审论文</span>'),
 ('<p>Thank you for visiting my page. I am an Assistant Professor in the Department of Human Resource Management &amp; Organizational Behavior at the University of Groningen, and my research theme is coordination for creativity and change: how teams coordinate their members’ contributions so that these turn into creativity and change in organizations.</p>',
  '<p>Bedankt voor uw bezoek aan mijn pagina. Ik ben universitair docent bij de vakgroep Human Resource Management &amp; Organisatiegedrag van de Rijksuniversiteit Groningen. Mijn onderzoeksthema is coördinatie voor creativiteit en verandering: hoe teams de bijdragen van hun leden zo op elkaar afstemmen dat die leiden tot creativiteit en verandering in organisaties.</p>',
  '<p>感谢访问我的主页。我是格罗宁根大学人力资源管理与组织行为学系的助理教授，研究主题是“为创造力与变革而协调”：团队如何协调成员的贡献，使之转化为组织中的创造力与变革。</p>'),
 ('<p>I conduct field studies and laboratory and field experiments, using social network analysis, multilevel modeling, meta-analysis and scale development.</p>',
  '<p>Ik doe veldonderzoek en laboratorium- en veldexperimenten, en gebruik daarbij sociale-netwerkanalyse, multilevelmodellen, meta-analyse en schaalontwikkeling.</p>',
  '<p>我开展实地研究以及实验室实验和现场实验，使用社会网络分析、多层次模型、元分析和量表开发等方法。</p>'),
 ('<p>I am an Assistant Professor in the Department of Human Resource Management &amp; Organizational Behavior, Faculty of Economics and Business, at the University of Groningen, the Netherlands. I joined in 2016 and have been Assistant Professor 1 (UD1) since October 2019. I am also a FEBRI Fellow in the Organizational Behavior program. I obtained my Ph.D. in Organizational Behavior from Erasmus University Rotterdam, the Netherlands, and spent a spring as a visiting scholar at Penn State University.</p>',
  '<p>Ik ben universitair docent bij de vakgroep Human Resource Management &amp; Organisatiegedrag van de Faculteit Economie en Bedrijfskunde van de Rijksuniversiteit Groningen. Ik begon in 2016 en ben sinds oktober 2019 universitair docent 1 (UD1). Ook ben ik FEBRI Fellow binnen het programma Organizational Behavior. Ik promoveerde in organisatiegedrag aan de Erasmus Universiteit Rotterdam en was een voorjaar gastonderzoeker aan Penn State University.</p>',
  '<p>我是荷兰格罗宁根大学经济与商学院人力资源管理与组织行为学系的助理教授。我于 2016 年入职，自 2019 年 10 月起任一级助理教授（UD1），同时是 FEBRI 研究院组织行为项目研究员（FEBRI Fellow）。我在荷兰鹿特丹伊拉斯谟大学获得组织行为学博士学位，并曾在宾夕法尼亚州立大学做过一个春季学期的访问学者。</p>'),
 ('<p>My research theme is coordination for creativity and change in organizations. I examine how teams coordinate their members’ contributions for creativity and change-oriented behavior and outcomes, at the individual and the team level and across the boundary between work and home. The work has four connected strands: coordination via key players in team structures, such as creative stars, central leaders and idea owners; the social processes through which ideas and voice become visible and get selected, including information sharing of external ideas; coordination mechanisms and the conditions under which they work, such as creative process engagement differentiation as a way for teams to coordinate under time constraints, and rituals that carry from family to work; and coordination in new forms of work, from visibility in hybrid work to human leadership of teams of AI agents.</p>',
  '<p>Mijn onderzoeksthema is coördinatie voor creativiteit en verandering in organisaties. Ik onderzoek hoe teams de bijdragen van hun leden op elkaar afstemmen voor creativiteit en veranderingsgericht gedrag en resultaten, op het niveau van individu en team en over de grens tussen werk en thuis heen. Het werk kent vier samenhangende lijnen: coördinatie via sleutelfiguren in teamstructuren, zoals creatieve sterren, centrale leiders en ideeneigenaren; de sociale processen waardoor ideeën en voice zichtbaar worden en geselecteerd worden, waaronder het delen van ideeën van buiten het team; coördinatiemechanismen en de omstandigheden waaronder ze werken, zoals differentiatie in betrokkenheid bij het creatieve proces als manier waarop teams onder tijdsdruk coördineren, en rituelen die van gezin naar werk doorwerken; en coördinatie in nieuwe vormen van werk, van zichtbaarheid bij hybride werken tot menselijk leiderschap van teams van AI-agenten.</p>',
  '<p>我的研究主题是“为组织中的创造力与变革而协调”。我研究团队如何协调成员的贡献，以实现创造力、变革导向行为及其成果，研究横跨个体与团队层面，也跨越工作与家庭的边界。研究包括四条相互关联的主线：通过团队结构中的关键人物进行协调，如创意明星、中心领导者和创意提出者；创意与建言被看见、被筛选的社会过程，包括外部创意的信息分享；协调机制及其发挥作用的条件，例如团队在时间压力下借助创造过程投入分化进行协调，以及从家庭延续到工作的仪式；以及新工作形式中的协调，从混合办公中的可见性到人类对 AI 智能体团队的领导。</p>'),
 ('<p>I use field studies, laboratory and field experiments, social network analysis, meta-analysis, multilevel analysis and scale development.</p>',
  '<p>Ik gebruik veldonderzoek, laboratorium- en veldexperimenten, sociale-netwerkanalyse, meta-analyse, multilevelanalyse en schaalontwikkeling.</p>',
  '<p>我使用的方法包括实地研究、实验室与现场实验、社会网络分析、元分析、多层次分析和量表开发。</p>'),
 ('<li class="chip">Star performers &amp; central leaders</li>', '<li class="chip">Sterspelers &amp; centrale leiders</li>', '<li class="chip">明星员工与中心领导者</li>'),
 ('<li class="chip">Voice</li>', '<li class="chip">Voice</li>', '<li class="chip">建言</li>'),
 ('<li class="chip">Rituals at work and home</li>', '<li class="chip">Rituelen op het werk en thuis</li>', '<li class="chip">工作与家庭中的仪式</li>'),
 ('<li class="chip">Hybrid work</li>', '<li class="chip">Hybride werken</li>', '<li class="chip">混合办公</li>'),
 ('<li class="chip">Human leadership of AI teams</li>', '<li class="chip">Menselijk leiderschap van AI-teams</li>', '<li class="chip">人类领导 AI 团队</li>'),
 ('<li class="chip">Creative problem solving</li>', '<li class="chip">Creatief probleemoplossen</li>', '<li class="chip">创造性问题解决</li>'),
 ('<p class="mute" style="margin:6px 0 0;font-size:14.5px">Coordination for creativity and change.</p>', '<p class="mute" style="margin:6px 0 0;font-size:14.5px">Coördinatie voor creativiteit en verandering.</p>', '<p class="mute" style="margin:6px 0 0;font-size:14.5px">为创造力与变革而协调。</p>'),
 # bio service
 ('<li><span>Principal investigator, NWO Open Competition XS project<small>2026 to 2027</small>', '<li><span>Hoofdaanvrager en projectleider, NWO Open Competitie XS-project<small>2026 tot 2027</small>', '<li><span>荷兰研究理事会（NWO）Open Competition XS 项目负责人<small>2026 至 2027 年</small>'),
 ('<li><span>Member, Faculty Assessment Committee, Faculty of Economics and Business<small>2024 to present</small>', '<li><span>Lid, facultaire beoordelingscommissie, Faculteit Economie en Bedrijfskunde<small>2024 tot heden</small>', '<li><span>经济与商学院学院评审委员会委员<small>2024 年至今</small>'),
 ('<li><span>Coordinator, UD/UHD meetings, Department of HRM &amp; OB<small>2025 to present</small>', '<li><span>Coördinator, UD/UHD-overleg, vakgroep HRM &amp; OB<small>2025 tot heden</small>', '<li><span>人力资源管理与组织行为学系助理教授/副教授例会召集人<small>2025 年至今</small>'),
 ('<li><span>Coordinator, Master internship program, MSc HRM<small>2016 to 2022, 2023 to present</small>', '<li><span>Coördinator, stageprogramma master HRM<small>2016 tot 2022, 2023 tot heden</small>', '<li><span>人力资源管理硕士实习项目协调人<small>2016 至 2022 年，2023 年至今</small>'),
 ('<li><span>Member, award committee, Organizational Behavior Division, Academy of Management<small>2025</small>', '<li><span>Lid, prijscommissie, Organizational Behavior Division, Academy of Management<small>2025</small>', '<li><span>美国管理学会（AOM）组织行为分会奖项委员会委员<small>2025 年</small>'),
 ('<li><span>Secretary, master graduation ceremonies, Faculty of Economics and Business<small>2017 to present</small>', '<li><span>Secretaris, masterdiplomauitreikingen, Faculteit Economie en Bedrijfskunde<small>2017 tot heden</small>', '<li><span>经济与商学院硕士毕业典礼秘书<small>2017 年至今</small>'),
 ('<li><span>Member, Faculty Council, Faculty of Economics and Business<small>2019 to 2021</small>', '<li><span>Lid, Faculteitsraad, Faculteit Economie en Bedrijfskunde<small>2019 tot 2021</small>', '<li><span>经济与商学院院务委员会委员<small>2019 至 2021 年</small>'),
 ('<li><span>Coordinator, CONINC interdisciplinary research center, University of Groningen<small>2016 to 2020</small>', '<li><span>Coördinator, interdisciplinair onderzoekscentrum CONINC, Rijksuniversiteit Groningen<small>2016 tot 2020</small>', '<li><span>格罗宁根大学 CONINC 跨学科研究中心协调人<small>2016 至 2020 年</small>'),
 ('<li><span>Vice-chair, Research Lab committee, Faculty of Economics and Business, University of Groningen<small>2017 to 2019</small>', '<li><span>Vicevoorzitter, Research Lab-commissie, Faculteit Economie en Bedrijfskunde, Rijksuniversiteit Groningen<small>2017 tot 2019</small>', '<li><span>格罗宁根大学经济与商学院 Research Lab 委员会副主席<small>2017 至 2019 年</small>'),
 (' · PLOS ONE · and others</small>', ' · PLOS ONE · en andere</small>', ' · PLOS ONE 等</small>'),
 ('<li><span>Member, PhD defense committees<small>University of Groningen (2020, 2023) · Fudan University (2021)</small>', '<li><span>Lid, promotiecommissies<small>Rijksuniversiteit Groningen (2020, 2023) · Fudan University (2021)</small>', '<li><span>博士论文答辩委员会委员<small>格罗宁根大学（2020、2023 年）· 复旦大学（2021 年）</small>'),
 # bio grants and awards
 ('<h2>Grants</h2>', '<h2>Subsidies</h2>', '<h2>科研项目与资助</h2>'),
 ('<h2>Awards</h2>', '<h2>Prijzen</h2>', '<h2>奖项</h2>'),
 ('<li><span>NWO Open Competition SSH XS, sole applicant and principal investigator<small>Human leadership of multi-agent AI teams for creative problem-solving · 2026 to 2027</small>',
  '<li><span>NWO Open Competitie SGW XS, enige aanvrager en projectleider<small>Human leadership of multi-agent AI teams for creative problem-solving · 2026 tot 2027</small>',
  '<li><span>荷兰研究理事会（NWO）Open Competition SSH XS，唯一申请人及项目负责人<small>Human leadership of multi-agent AI teams for creative problem-solving · 2026 至 2027 年</small>'),
 ('<li><span>FEB starting grant, University of Groningen<small>Funds a four-year PhD position</small>', '<li><span>FEB-startsubsidie, Rijksuniversiteit Groningen<small>Financiert een vierjarige promotieplaats</small>', '<li><span>格罗宁根大学经济与商学院启动基金<small>资助一个四年期博士职位</small>'),
 ('<li><span>Team member, National Natural Science Foundation of China project<small>2017 to 2018</small>', '<li><span>Teamlid, project van de National Natural Science Foundation of China<small>2017 tot 2018</small>', '<li><span>国家自然科学基金项目成员<small>2017 至 2018 年</small>'),
 ('<li><span>Travel grant, Erasmus Trust Fund<small>Research visit to Penn State University</small>', '<li><span>Reisbeurs, Erasmus Trustfonds<small>Onderzoeksbezoek aan Penn State University</small>', '<li><span>伊拉斯谟信托基金差旅资助<small>赴宾夕法尼亚州立大学研究访问</small>'),
 ('<li><span>Best Paper Proceedings, Academy of Management Annual Meeting, and nominee for the Best Paper Award, Managerial and Organizational Cognition Division<small>',
  '<li><span>Best Paper Proceedings, jaarcongres Academy of Management, en genomineerd voor de Best Paper Award, Managerial and Organizational Cognition Division<small>',
  '<li><span>入选美国管理学会（AOM）年会最佳论文集（Best Paper Proceedings），并获管理与组织认知（MOC）分会最佳论文奖提名<small>'),
 ('<li><span>Best Paper Proceedings, Academy of Management Annual Meeting, and Best Dissertation-Based Paper Award, Organizational Behavior Division, awarded to my PhD student Cheng Chen<small>',
  '<li><span>Best Paper Proceedings, jaarcongres Academy of Management, en Best Dissertation-Based Paper Award, Organizational Behavior Division, toegekend aan mijn promovendus Cheng Chen<small>',
  '<li><span>入选美国管理学会（AOM）年会最佳论文集（Best Paper Proceedings），并获组织行为分会最佳博士论文论文奖（授予我指导的博士生 Cheng Chen）<small>'),
 ('<li><span>Top Cited Article, Wiley, Journal of Occupational and Organizational Psychology<small>', '<li><span>Top Cited Article, Wiley, Journal of Occupational and Organizational Psychology<small>', '<li><span>Wiley 高被引论文证书，Journal of Occupational and Organizational Psychology<small>'),
 ('<li><span>Editor Commendation, Journal of Business and Psychology<small>Yuan &amp; van Knippenberg (2022), one of 13 papers selected from about 1,000 submissions</small>',
  '<li><span>Editor Commendation, Journal of Business and Psychology<small>Yuan &amp; van Knippenberg (2022), een van 13 artikelen gekozen uit ongeveer 1.000 inzendingen</small>',
  '<li><span>Journal of Business and Psychology 主编嘉许（Editor Commendation）<small>Yuan &amp; van Knippenberg (2022)，从约 1,000 篇投稿中选出的 13 篇论文之一</small>'),
 ('<li><span>Among the most-read articles of the British Psychological Society<small>', '<li><span>Een van de meest gelezen artikelen van de British Psychological Society<small>', '<li><span>英国心理学会年度阅读量最高的期刊论文之一<small>'),
 ('<li><span>Top Talent Program, Erasmus University Rotterdam</span>', '<li><span>Top Talent-programma, Erasmus Universiteit Rotterdam</span>', '<li><span>鹿特丹伊拉斯谟大学顶尖人才计划（Top Talent Program）</span>'),
 # research: work in progress
 ('<h2>Work in progress</h2><span class="meta">December 2026</span>', '<h2>Lopend werk</h2><span class="meta">December 2026</span>', '<h2>在研成果</h2><span class="meta">2026 年 12 月</span>'),
 ('<small>Revise and resubmit, Organizational Behavior and Human Decision Processes</small>', '<small>Revise and resubmit, Organizational Behavior and Human Decision Processes</small>', '<small>修改后重投（R&amp;R），Organizational Behavior and Human Decision Processes</small>'),
 ('<small>Under review, Organization Science</small>', '<small>In review, Organization Science</small>', '<small>审稿中，Organization Science</small>'),
 ('<small>Revision submitted, Applied Psychology: An International Review</small>', '<small>Revisie ingediend, Applied Psychology: An International Review</small>', '<small>修改稿已提交，Applied Psychology: An International Review</small>'),
 ('<small>Revise and resubmit, Psychology of Aesthetics, Creativity, and the Arts</small>', '<small>Revise and resubmit, Psychology of Aesthetics, Creativity, and the Arts</small>', '<small>修改后重投（R&amp;R），Psychology of Aesthetics, Creativity, and the Arts</small>'),
 ('<small>NWO Open Competition XS project, 2026 to 2027 · experiment in preparation</small>', '<small>NWO Open Competitie XS-project, 2026 tot 2027 · experiment in voorbereiding</small>', '<small>NWO Open Competition XS 项目，2026 至 2027 年 · 实验筹备中</small>'),
 # education
 ('<span class="ev">from 2026</span>', '<span class="ev">vanaf 2026</span>', '<span class="ev">2026 年起</span>'),
 ('<h3>PhD students</h3>', '<h3>Promovendi</h3>', '<h3>博士生</h3>'),
 ('<h3>Master students</h3>', '<h3>Masterstudenten</h3>', '<h3>硕士生</h3>'),
 ('<li><span>Yi Qu, promoter and daily supervisor<small>Working from home, managerial visibility and gender equality in careers · since 2024</small></span><span class="ev">Current</span>',
  '<li><span>Yi Qu, promotor en dagelijks begeleider<small>Thuiswerken, zichtbaarheid voor leidinggevenden en gendergelijkheid in loopbanen · sinds 2024</small></span><span class="ev">Lopend</span>',
  '<li><span>Yi Qu，博士导师（promotor）及日常指导<small>居家办公、管理者可见性与职业发展中的性别平等 · 2024 年起</small></span><span class="ev">在读</span>'),
 ('<li><span>Dr. Cheng Chen, with Prof. dr. Bernard Nijstad<small>Defended 2025 · now Lecturer, Newcastle Business School, University of Newcastle, Australia</small>',
  '<li><span>Dr. Cheng Chen, met Prof. dr. Bernard Nijstad<small>Gepromoveerd in 2025 · nu Lecturer, Newcastle Business School, University of Newcastle, Australië</small>',
  '<li><span>Cheng Chen 博士，与 Bernard Nijstad 教授共同指导<small>2025 年答辩 · 现任澳大利亚纽卡斯尔大学纽卡斯尔商学院讲师</small>'),
 ('<li><span>Dr. Suqing Wu, with Prof. dr. Bernard Nijstad<small>Defended 2021 · now Assistant Professor, Zhejiang University, China</small>',
  '<li><span>Dr. Suqing Wu, met Prof. dr. Bernard Nijstad<small>Gepromoveerd in 2021 · nu universitair docent, Zhejiang University, China</small>',
  '<li><span>Suqing Wu 博士，与 Bernard Nijstad 教授共同指导<small>2021 年答辩 · 现任浙江大学助理教授（准聘）</small>'),
 ('<li><span>Master theses, MSc HRM<small>2016 to present</small></span></li><li><span>Master internships, MSc HRM<small>Program coordinator</small></span></li>',
  '<li><span>Masterscripties, MSc HRM<small>2016 tot heden</small></span></li><li><span>Masterstages, MSc HRM<small>Programmacoördinator</small></span></li>',
  '<li><span>硕士论文，人力资源管理硕士项目<small>2016 年至今</small></span></li><li><span>硕士实习，人力资源管理硕士项目<small>项目协调人</small></span></li>'),
 ('>University Teaching Qualification (UTQ), 2018.<', '>Basiskwalificatie Onderwijs (BKO), 2018.<', '>格罗宁根大学教学资格认证（UTQ），2018 年。<'),

 # sub heroes
 ('data-decipher>Bio</h1>', 'data-decipher>Bio</h1>', 'data-decipher>简介</h1>'),
 ('data-decipher>Research</h1>', 'data-decipher>Onderzoek</h1>', 'data-decipher>研究</h1>'),
 ('data-decipher>Practice</h1>', 'data-decipher>Praktijk</h1>', 'data-decipher>实践</h1>'),
 ('data-decipher>Education</h1>', 'data-decipher>Onderwijs</h1>', 'data-decipher>教学</h1>'),
 ('data-decipher>Personal</h1>', 'data-decipher>Persoonlijk</h1>', 'data-decipher>个人</h1>'),
 ('<p class="credit">Photo: Yingjie Yuan</p>', '<p class="credit">Foto: Yingjie Yuan</p>', '<p class="credit">照片：Yingjie Yuan</p>'),

 # bio
 ('<h2>Biography</h2><span class="meta">Groningen, NL</span>', '<h2>Biografie</h2><span class="meta">Groningen, NL</span>', '<h2>个人简介</h2><span class="meta">荷兰 格罗宁根</span>'),
 ('aria-label="Research interests"', 'aria-label="Onderzoeksthema’s"', 'aria-label="研究兴趣"'),
 ('<li class="chip">Star performers</li>', '<li class="chip">Sterspelers</li>', '<li class="chip">明星员工</li>'),
 ('<li class="chip">Idea selection</li>', '<li class="chip">Ideeselectie</li>', '<li class="chip">创意筛选</li>'),
 ('<aside class="side rv"><h3 style="margin-top:0">Contact</h3>', '<aside class="side rv"><h3 style="margin-top:0">Contact</h3>', '<aside class="side rv"><h3 style="margin-top:0">联系方式</h3>'),
 ('<h3>Profiles</h3>', '<h3>Profielen</h3>', '<h3>个人主页</h3>'),
 ('">University of Groningen</a><br>', '">Rijksuniversiteit Groningen</a><br>', '">格罗宁根大学</a><br>'),
 ('">Research portal</a>', '">Onderzoeksportaal</a>', '">科研门户</a>'),
 ('<h2>Path</h2>', '<h2>Loopbaan</h2>', '<h2>经历</h2>'),
 ('aria-label="Filter timeline"', 'aria-label="Tijdlijn filteren"', 'aria-label="筛选时间线"'),
 ('data-f="all">All</button>', 'data-f="all">Alles</button>', 'data-f="all">全部</button>'),
 ('data-f="work">Positions</button>', 'data-f="work">Functies</button>', 'data-f="work">任职</button>'),
 ('data-f="edu">Education</button>', 'data-f="edu">Opleiding</button>', 'data-f="edu">教育</button>'),
 ('<h2>Service</h2>', '<h2>Bestuur en dienstverlening</h2>', '<h2>学术服务</h2>'),
 ('<li><span>Ad hoc reviewer<small>', '<li><span>Ad-hocreviewer<small>', '<li><span>特邀审稿人<small>'),
 ('<li><span>Conference reviewer<small>Academy of Management (2010 to present) · INGRoup (2014 to present) · IACMR (2010 to present)</small>',
  '<li><span>Reviewer voor congressen<small>Academy of Management (2010 tot heden) · INGRoup (2014 tot heden) · IACMR (2010 tot heden)</small>',
  '<li><span>学术会议审稿人<small>Academy of Management（2010 年至今）· INGRoup（2014 年至今）· IACMR（2010 年至今）</small>'),
 ('<li><span>PhD Student Representative, IACMR<small>2013 to 2015</small>', '<li><span>Vertegenwoordiger promovendi, IACMR<small>2013 tot 2015</small>', '<li><span>IACMR 博士生代表<small>2013 至 2015 年</small>'),
 ('<h3>Memberships</h3>', '<h3>Lidmaatschappen</h3>', '<h3>学术团体会员</h3>'),
 ('<li><span>Academy of Management, OB and MOC divisions<small>Since 2014</small>', '<li><span>Academy of Management, divisies OB en MOC<small>Sinds 2014</small>', '<li><span>Academy of Management（OB 与 MOC 分会）<small>2014 年起</small>'),
 ('<li><span>INSNA, International Network for Social Network Analysis<small>Since 2015</small>', '<li><span>INSNA, International Network for Social Network Analysis<small>Sinds 2015</small>', '<li><span>INSNA 国际社会网络分析学会<small>2015 年起</small>'),
 ('<li><span>INGRoup, Interdisciplinary Network for Group Research<small>Since 2015</small>', '<li><span>INGRoup, Interdisciplinary Network for Group Research<small>Sinds 2015</small>', '<li><span>INGRoup 跨学科群体研究网络<small>2015 年起</small>'),

 # research
 ('<h2>Co-author network</h2>', '<h2>Co-auteursnetwerk</h2>', '<h2>合作者网络</h2>'),
 ('Each dot is a co-author; size shows shared papers. Inner ring: repeat co-authors. Hover a dot, or click it to show only the papers you wrote together.',
  'Elke stip is een co-auteur; de grootte toont het aantal gezamenlijke artikelen. Binnenste ring: vaste co-auteurs. Beweeg over een stip, of klik erop om alleen de gezamenlijke artikelen te tonen.',
  '每个圆点代表一位合作者，大小表示合作论文数量。内圈为多次合作的作者。将鼠标移到圆点上查看，点击即可只显示与该作者合作的论文。'),
 ('<span class="lbl" id="nl">Showing all co-authors</span>', '<span class="lbl" id="nl">Alle co-auteurs</span>', '<span class="lbl" id="nl">显示全部合作者</span>'),
 ('<h2>Output by year</h2>', '<h2>Output per jaar</h2>', '<h2>逐年成果</h2>'),
 ('>Click a bar to show that year.<', '>Klik op een balk om dat jaar te tonen.<', '>点击柱条可只显示该年份。<'),
 ('aria-label="Filter by year"', 'aria-label="Filteren op jaar"', 'aria-label="按年份筛选"'),
 ('<h3>Interests</h3>', '<h3>Thema’s</h3>', '<h3>研究兴趣</h3>'),
 ('<li class="chip">Team creativity</li>', '<li class="chip">Teamcreativiteit</li>', '<li class="chip">团队创造力</li>'),
 ('<li class="chip">Social networks</li>', '<li class="chip">Sociale netwerken</li>', '<li class="chip">社会网络</li>'),
 ('<h2>Publications</h2><span class="meta">2009 – Today</span>', '<h2>Publicaties</h2><span class="meta">2009 – nu</span>', '<h2>发表论文</h2><span class="meta">2009 – 至今</span>'),
 ('aria-label="Filter by type"', 'aria-label="Filteren op type"', 'aria-label="按类型筛选"'),
 ('<span class="skip">Search publications</span><input id="q" type="search" placeholder="Search title, co-author or journal" aria-label="Search publications">',
  '<span class="skip">Publicaties zoeken</span><input id="q" type="search" placeholder="Zoek op titel, co-auteur of tijdschrift" aria-label="Publicaties zoeken">',
  '<span class="skip">搜索论文</span><input id="q" type="search" placeholder="搜索标题、合作者或期刊" aria-label="搜索论文">'),

 # practice
 ('<h2>Research in motion</h2><span class="meta">Videos · 2026</span>', "<h2>Onderzoek in beweging</h2><span class=\"meta\">Video's · 2026</span>", '<h2>动起来的研究</h2><span class="meta">视频 · 2026</span>'),
 ('Short videos that turn findings into implications for practitioners in different fields. Pick a domain to see what a study means for your work.',
  "Korte video's die onderzoeksresultaten vertalen naar lessen voor professionals in verschillende sectoren. Kies een sector om te zien wat een studie betekent voor uw werk.",
  '用短视频把研究发现转化为对不同领域从业者的启示。选择一个领域，看看研究对你的工作意味着什么。'),
 ('aria-label="Filter videos by domain"', "aria-label=\"Video's filteren op sector\"", 'aria-label="按领域筛选视频"'),
 ('<h2>Writing for practice</h2>', '<h2>Schrijven voor de praktijk</h2>', '<h2>面向实践的写作</h2>'),
 ('aria-label="Filter by topic"', 'aria-label="Filteren op onderwerp"', 'aria-label="按主题筛选"'),

 # education
 ('<h2>Courses</h2><span class="meta">University of Groningen · 2016 – Today</span>', '<h2>Vakken</h2><span class="meta">Rijksuniversiteit Groningen · 2016 – nu</span>', '<h2>课程</h2><span class="meta">格罗宁根大学 · 2016 – 至今</span>'),
 ('color:var(--k2)">Bachelor</h2>', 'color:var(--k2)">Bachelor</h2>', 'color:var(--k2)">本科</h2>'),
 ('color:var(--k2)">Master</h2>', 'color:var(--k2)">Master</h2>', 'color:var(--k2)">硕士</h2>'),
 ('color:var(--k2)">Research master</h2>', 'color:var(--k2)">Researchmaster</h2>', 'color:var(--k2)">研究型硕士</h2>'),
 ('aria-label="Bachelor keywords"', 'aria-label="Trefwoorden bachelor"', 'aria-label="本科关键词"'),
 ('aria-label="Master keywords"', 'aria-label="Trefwoorden master"', 'aria-label="硕士关键词"'),
 ('aria-label="Research master keywords"', 'aria-label="Trefwoorden researchmaster"', 'aria-label="研究型硕士关键词"'),
 ('<li class="chip">Human resource management</li>', '<li class="chip">Human resource management</li>', '<li class="chip">人力资源管理</li>'),
 ('<li class="chip">Organizational behavior</li>', '<li class="chip">Organisatiegedrag</li>', '<li class="chip">组织行为</li>'),
 ('<li class="chip">Work design</li>', '<li class="chip">Werkontwerp</li>', '<li class="chip">工作设计</li>'),
 ('<li class="chip">Team processes</li>', '<li class="chip">Teamprocessen</li>', '<li class="chip">团队过程</li>'),
 ('<li class="chip">Research skills</li>', '<li class="chip">Onderzoeksvaardigheden</li>', '<li class="chip">研究技能</li>'),
 ('<li class="chip">Behavioral science</li>', '<li class="chip">Gedragswetenschap</li>', '<li class="chip">行为科学</li>'),
 ('<li class="chip">Innovation</li>', '<li class="chip">Innovatie</li>', '<li class="chip">创新</li>'),
 ('<li class="chip">Research design</li>', '<li class="chip">Onderzoeksopzet</li>', '<li class="chip">研究设计</li>'),
 ('<h2>Supervision</h2>', '<h2>Begeleiding</h2>', '<h2>指导学生</h2>'),
 ('<h2>Earlier teaching</h2>', '<h2>Eerder onderwijs</h2>', '<h2>以往教学</h2>'),
 ('>Erasmus University Rotterdam, 2013 to 2015<', '>Erasmus Universiteit Rotterdam, 2013 tot 2015<', '>鹿特丹伊拉斯谟大学，2013 至 2015 年<'),
 ('<small>Master</small>', '<small>Master</small>', '<small>硕士</small>'),
 ('<small>Bachelor</small>', '<small>Bachelor</small>', '<small>本科</small>'),
 ('Organizational Behavior, workshops<', 'Organizational Behavior, werkgroepen<', 'Organizational Behavior，研讨课<'),
 ('Human Resource Management, team negotiation workshop<', 'Human Resource Management, workshop teamonderhandelen<', 'Human Resource Management，团队谈判工作坊<'),

 # personal
 ('aria-label="Photo viewer"', "aria-label=\"Fotoviewer\"", 'aria-label="照片查看器"'),
 ('aria-label="Previous photo"', 'aria-label="Vorige foto"', 'aria-label="上一张"'),
 ('aria-label="Next photo"', 'aria-label="Volgende foto"', 'aria-label="下一张"'),
 ('aria-label="Close"', 'aria-label="Sluiten"', 'aria-label="关闭"'),
 ('alt="Expressionist painting of an orchard: dark winding tree trunks among blocks of bright green, blue and violet foliage, with a pink post and a gate"',
  'alt="Expressionistisch schilderij van een boomgaard: donkere kronkelende stammen tussen vlakken felgroen, blauw en violet gebladerte, met een roze paal en een hek"',
  'alt="表现主义风格的果园画：深色弯曲的树干，穿插着亮绿、蓝和紫色的大块树叶，画中还有一根粉色柱子和一扇门"'),
 ('<h2>A painting from my campus</h2>', '<h2>Een schilderij van mijn campus</h2>', '<h2>来自我校园的一幅画</h2>'),
 ("<p>This painting is by Alida Pott (1888 to 1931), a member of De Ploeg, the Groningen artists' circle that brought expressionism to the northern Netherlands. She painted the orchard at Blauwborgje, on the north side of the city, next to what is now the Zernike campus, where I work.</p>",
  '<p>Dit schilderij is van Alida Pott (1888–1931), lid van De Ploeg, de Groningse kunstenaarskring die het expressionisme naar Noord-Nederland bracht. Ze schilderde de boomgaard bij Blauwborgje, aan de noordkant van de stad, naast wat nu de Zernikecampus is, waar ik werk.</p>',
  '<p>这幅画出自 Alida Pott（1888–1931）之手。她是 De Ploeg 画派的成员，这个格罗宁根艺术家团体把表现主义带到了荷兰北部。她画的是城北 Blauwborgje 的果园，就在如今我工作的 Zernike 校区旁边。</p>'),
 ('<i>Boomgaard Blauwborgje</i> (Orchard at Blauwborgje), 1920. Oil on board, Groninger Museum. <a href="https://commons.wikimedia.org/wiki/File:Boomgaard_Blauwborgje.jpg">Public domain, via Wikimedia Commons</a>.',
  '<i>Boomgaard Blauwborgje</i>, 1920. Olieverf op paneel, Groninger Museum. <a href="https://commons.wikimedia.org/wiki/File:Boomgaard_Blauwborgje.jpg">Publiek domein, via Wikimedia Commons</a>.',
  '<i>Boomgaard Blauwborgje</i>（Blauwborgje 的果园），1920 年。木板油画，格罗宁根博物馆。<a href="https://commons.wikimedia.org/wiki/File:Boomgaard_Blauwborgje.jpg">公有领域，来自 Wikimedia Commons</a>。'),
]

# ---------------------------------------------------------------- script text
# Shown by the page scripts through tr(). {0} and {1} are filled in by the script.
JS = {
 'nl': {
  'Copied': 'Gekopieerd', 'Copy not allowed here': 'Kopiëren is hier niet toegestaan', 'Citation copied': 'Bronvermelding gekopieerd',
  'team creativity': 'teamcreativiteit', 'social network dynamics': 'dynamiek van sociale netwerken', 'team information processes': 'informatieprocessen in teams',
  'knowledge transfer': 'kennisoverdracht', 'star performers': 'sterspelers', 'idea selection': 'ideeselectie',
  'rituals at work and home': 'rituelen op het werk en thuis', 'hybrid work': 'hybride werken', 'human leadership of AI teams': 'menselijk leiderschap van AI-teams',
  'Journal article': 'Tijdschriftartikel', 'Book chapter': 'Boekhoofdstuk', 'Conference': 'Congres', 'Earlier work': 'Eerder werk', 'All': 'Alles',
  'Copy citation': 'Kopieer bronvermelding', 'No publications match. Clear the search or filters.': 'Geen publicaties gevonden. Wis de zoekterm of filters.',
  'with {0}': 'met {0}', '{0} of {1} items': '{0} van {1} items', 'clear filters': 'filters wissen', 'Showing all co-authors': 'Alle co-auteurs',
  '{0}: 1 item': '{0}: 1 item', '{0}: {1} items': '{0}: {1} items', 'Papers with {0} ({1}) · click again to clear': 'Artikelen met {0} ({1}) · klik nogmaals om te wissen',
  'Teams': 'Teams', 'Leadership': 'Leiderschap', 'Networking': 'Netwerken', 'Star performers': 'Sterspelers',
  'HRM & OB blog': 'HRM & OB-blog', 'Read on the blog': 'Lees op de blog', '{0} of {1} posts': '{0} van {1} blogs',
  'January 2021': 'Januari 2021', 'February 2020': 'Februari 2020', 'May 2019': 'Mei 2019', 'October 2018': 'Oktober 2018', 'June 2017': 'Juni 2017',
  'Management': 'Management', 'Based on': 'Gebaseerd op', 'Watch the video': 'Bekijk de video',
  'Healthcare': 'Zorg', 'Technology': 'Technologie', 'Education': 'Onderwijs', 'Public sector': 'Publieke sector', 'Creative industries': 'Creatieve sector', 'Finance': 'Financiële sector',
  'Watch': 'Bekijk', 'Coming soon': 'Binnenkort', '{0} · coming soon': '{0} · binnenkort', "The first videos are in production": "De eerste video's worden gemaakt",
  'Videos for {0} are on the way': "Video's voor de {0} komen eraan",
  'Each video takes one finding, such as how teams select ideas or why stars help or hurt, and shows what it means in a specific field.':
   'Elke video neemt één bevinding, zoals hoe teams ideeën kiezen of waarom sterspelers helpen of juist schaden, en laat zien wat die betekent in een specifieke sector.',
  '2019 to present': '2019 tot heden', 'Assistant Professor 1 (UD1), HRM & OB': 'Universitair docent 1 (UD1), HRM & OB',
  '2021 to present': '2021 tot heden', 'FEBRI Fellow (OB)': 'FEBRI Fellow (OB)', 'Singapore Management University, Singapore': 'Singapore Management University, Singapore',
  '2016 to 2019': '2016 tot 2019', 'Assistant Professor 2 (UD2), HRM & OB': 'Universitair docent 2 (UD2), HRM & OB',
  '2012': '2012', 'Summer School in Social Science Data Analysis': 'Summer School in Social Science Data Analysis', 'University of Essex, United Kingdom': 'University of Essex, Verenigd Koninkrijk',
  '2016 to present': '2016 tot heden', 'Assistant Professor of HRM & OB': 'Universitair docent HRM & OB', 'University of Groningen, the Netherlands': 'Rijksuniversiteit Groningen',
  '2012 to 2017': '2012 tot 2017', 'Ph.D., Organizational Behavior': 'Promotie, organisatiegedrag', 'Erasmus University Rotterdam, the Netherlands': 'Erasmus Universiteit Rotterdam',
  'April to June 2015': 'April tot juni 2015', 'Visiting scholar': 'Gastonderzoeker', 'Penn State University, United States': 'Penn State University, Verenigde Staten',
  '2008 to 2010': '2008 tot 2010', 'M.Sc., Organizational Behavior': 'M.Sc., organisatiegedrag', 'Renmin University of China': 'Renmin University of China',
  'Fall 2006': 'Najaar 2006', 'Exchange program': 'Uitwisseling', 'Singapore Management University': 'Singapore Management University',
  '2004 to 2008': '2004 tot 2008', 'B.S., Information Science and Information Systems (minor Economics)': 'B.S., informatiewetenschap en informatiesystemen (minor economie)', 'Wuhan University, China': 'Wuhan University, China',
  'Open photo {0} of {1}': 'Open foto {0} van {1}', 'Personal photograph {0}': 'Persoonlijke foto {0}',
 },
 'zh': {
  'Copied': '已复制', 'Copy not allowed here': '此处不允许复制', 'Citation copied': '引用已复制',
  'team creativity': '团队创造力', 'social network dynamics': '社会网络动态', 'team information processes': '团队信息过程',
  'knowledge transfer': '知识转移', 'star performers': '明星员工', 'idea selection': '创意筛选',
  'rituals at work and home': '工作与家庭中的仪式', 'hybrid work': '混合办公', 'human leadership of AI teams': '人类领导 AI 团队',
  'Journal article': '期刊论文', 'Book chapter': '书籍章节', 'Conference': '会议论文', 'Earlier work': '早期成果', 'All': '全部',
  'Copy citation': '复制引用', 'No publications match. Clear the search or filters.': '没有符合条件的论文。请清除搜索词或筛选条件。',
  'with {0}': '与 {0} 合作', '{0} of {1} items': '共 {1} 项，显示 {0} 项', 'clear filters': '清除筛选', 'Showing all co-authors': '显示全部合作者',
  '{0}: 1 item': '{0}：1 项', '{0}: {1} items': '{0}：{1} 项', 'Papers with {0} ({1}) · click again to clear': '与 {0} 合作的论文（{1}）· 再次点击取消',
  'Teams': '团队', 'Leadership': '领导力', 'Networking': '人脉网络', 'Star performers': '明星员工',
  'HRM & OB blog': 'HRM & OB 博客', 'Read on the blog': '在博客上阅读', '{0} of {1} posts': '共 {1} 篇，显示 {0} 篇',
  'January 2021': '2021 年 1 月', 'February 2020': '2020 年 2 月', 'May 2019': '2019 年 5 月', 'October 2018': '2018 年 10 月', 'June 2017': '2017 年 6 月',
  'Management': '管理', 'Based on': '基于', 'Watch the video': '观看视频',
  'Healthcare': '医疗健康', 'Technology': '科技', 'Education': '教育', 'Public sector': '公共部门', 'Creative industries': '创意产业', 'Finance': '金融',
  'Watch': '观看', 'Coming soon': '即将推出', '{0} · coming soon': '{0} · 即将推出', 'The first videos are in production': '首批视频正在制作中',
  'Videos for {0} are on the way': '面向{0}领域的视频即将推出',
  'Each video takes one finding, such as how teams select ideas or why stars help or hurt, and shows what it means in a specific field.':
   '每个视频围绕一项研究发现，例如团队如何筛选创意、明星员工为何有时助力有时拖累，并说明它对某个具体领域意味着什么。',
  '2019 to present': '2019 年至今', 'Assistant Professor 1 (UD1), HRM & OB': '一级助理教授（UD1），人力资源管理与组织行为学',
  '2021 to present': '2021 年至今', 'FEBRI Fellow (OB)': 'FEBRI 研究院研究员（组织行为）', 'Singapore Management University, Singapore': '新加坡管理大学',
  '2016 to 2019': '2016 至 2019 年', 'Assistant Professor 2 (UD2), HRM & OB': '二级助理教授（UD2），人力资源管理与组织行为学',
  '2012': '2012 年', 'Summer School in Social Science Data Analysis': '社会科学数据分析暑期学校', 'University of Essex, United Kingdom': '英国 埃塞克斯大学',
  '2016 to present': '2016 年至今', 'Assistant Professor of HRM & OB': '人力资源管理与组织行为学助理教授', 'University of Groningen, the Netherlands': '荷兰 格罗宁根大学',
  '2012 to 2017': '2012 至 2017 年', 'Ph.D., Organizational Behavior': '组织行为学博士', 'Erasmus University Rotterdam, the Netherlands': '荷兰 鹿特丹伊拉斯谟大学',
  'April to June 2015': '2015 年 4 月至 6 月', 'Visiting scholar': '访问学者', 'Penn State University, United States': '美国 宾夕法尼亚州立大学',
  '2008 to 2010': '2008 至 2010 年', 'M.Sc., Organizational Behavior': '组织行为学硕士', 'Renmin University of China': '中国人民大学',
  'Fall 2006': '2006 年秋季', 'Exchange program': '交换项目', 'Singapore Management University': '新加坡管理大学',
  '2004 to 2008': '2004 至 2008 年', 'B.S., Information Science and Information Systems (minor Economics)': '信息管理与信息系统学士（辅修经济学）', 'Wuhan University, China': '武汉大学',
  'Open photo {0} of {1}': '打开第 {0} 张照片（共 {1} 张）', 'Personal photograph {0}': '个人照片 {0}',
 },
}

# Chinese pages use the Chinese name; publications keep the English author format.
ZH_NAME = [
 ('<h1 data-decipher>Yingjie Yuan</h1>', '<h1 data-decipher>袁颖洁</h1>'),
 ('href="index.html">Yingjie Yuan</a>', 'href="index.html">袁颖洁 <span class="mute">Yingjie Yuan</span></a>'),
 ('<title>Yingjie Yuan</title>', '<title>袁颖洁 Yingjie Yuan</title>'),
 (' · Yingjie Yuan</title>', ' · 袁颖洁</title>'),
 ('</span> Yingjie Yuan · ', '</span> 袁颖洁 · '),
 ('照片：Yingjie Yuan', '照片：袁颖洁'),
 ('Yingjie Yuan 的肖像', '袁颖洁的肖像'),
 ('content="Yingjie Yuan，', 'content="袁颖洁（Yingjie Yuan），'),
]

PAGES = ['index.html', 'bio.html', 'research.html', 'practice.html', 'education.html', 'personal.html']


def _switch(lang, name):
    """Language links in the top menu, pointing at the same page in each language."""
    pre = '' if lang == 'en' else '../'
    href = {'en': pre + name, **{l: (name if l == lang else pre + l + '/' + name) for l in LANGS}}
    items = ''.join(
        f'<a href="{href[l]}" hreflang="{HTML_LANG[l]}" lang="{HTML_LANG[l]}" title="{NAMES[l]}"'
        + (' aria-current="true"' if l == lang else '') + f'>{LABEL[l]}</a>'
        for l in ['en'] + LANGS)
    return f'<div class="lang" role="navigation" aria-label="Language">{items}</div>'


def _alternates(name):
    base = 'https://yingjieyuan.github.io/'
    links = [f'<link rel="alternate" hreflang="en" href="{base}{name}">']
    links += [f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{base}{l}/{name}">' for l in LANGS]
    links.append(f'<link rel="alternate" hreflang="x-default" href="{base}{name}">')
    return '\n'.join(links).replace('index.html"', '"')


def localize(html, lang, name):
    head = _alternates(name)
    if lang != 'en':
        col = 1 + LANGS.index(lang)
        for row in sorted(PAGE, key=lambda r: -len(r[0])):
            en = row[0]
            if en in html:
                html = html.replace(en, row[col])
        if lang == 'zh':
            for en, zh in ZH_NAME:
                html = html.replace(en, zh)
        html = html.replace('<html lang="en">', f'<html lang="{HTML_LANG[lang]}">')
        # assets live one folder up
        html = re.sub(r'''(["'`(])(css|js|img|videos|files)/''', r'\1../\2/', html)
        head += f'\n<script>window.TR={json.dumps(JS[lang], ensure_ascii=False)}</script>'
        if lang == 'zh':
            head += '\n<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700&display=swap" rel="stylesheet">'
    html = html.replace('<!--HEADI18N-->', head).replace('<!--LANGSW-->', _switch(lang, name))
    return html


def check(pages):
    """Print any English snippet that matches none of the pages (it needs updating)."""
    allhtml = ''.join(pages.values())
    for row in PAGE:
        if row[0] not in allhtml:
            print('i18n: snippet not found in English pages:', row[0][:80])
