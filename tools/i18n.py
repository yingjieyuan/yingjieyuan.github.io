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
 ('<meta name="description" content="Yingjie Yuan, Assistant Professor of HRM & Organizational Behaviour at the University of Groningen.">',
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
 ('<p class="role">Assistant Professor, <b>Human Resource Management &amp; Organizational Behaviour</b>, Faculty of Economics and Business, University of Groningen.</p>',
  '<p class="role">Universitair docent, <b>Human Resource Management &amp; Organisatiegedrag</b>, Faculteit Economie en Bedrijfskunde, Rijksuniversiteit Groningen.</p>',
  '<p class="role">助理教授，<b>人力资源管理与组织行为学系</b>，格罗宁根大学经济与商学院。</p>'),
 ('<span id="typed">team creativity</span>', '<span id="typed">teamcreativiteit</span>', '<span id="typed">团队创造力</span>'),
 ('<a class="btn" href="research.html">Publications</a>', '<a class="btn" href="research.html">Publicaties</a>', '<a class="btn" href="research.html">发表论文</a>'),
 ('">University page</a>', '">Universiteitspagina</a>', '">大学主页</a>'),
 ('<h2>Research</h2><p>Team creativity, social networks, team information processing, star performers and idea selection.</p><span class="go"><span>Publications and co-author network</span>',
  '<h2>Onderzoek</h2><p>Teamcreativiteit, sociale netwerken, informatieverwerking in teams, sterspelers en ideeselectie.</p><span class="go"><span>Publicaties en co-auteursnetwerk</span>',
  '<h2>研究</h2><p>团队创造力、社会网络、团队信息加工、明星员工与创意筛选。</p><span class="go"><span>发表论文与合作者网络</span>'),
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
 ('<span>Journal articles</span>', '<span>Tijdschriftartikelen</span>', '<span>期刊论文</span>'),
 ('<span>Blog posts for practice</span>', '<span>Blogs voor de praktijk</span>', '<span>面向实践的博客文章</span>'),
 ('>Citation figures as of December 2026.<', '>Citatiecijfers per december 2026.<', '>引用数据截至 2026 年 12 月。<'),
 ('<h2>Hello</h2>', '<h2>Hallo</h2>', '<h2>你好</h2>'),
 ('<p>Thank you for visiting my page. I am an Assistant Professor in the Department of Human Resource Management &amp; Organizational Behaviour at the University of Groningen, and I study how teams create, connect and share knowledge.</p>',
  '<p>Bedankt voor uw bezoek aan mijn pagina. Ik ben universitair docent bij de vakgroep Human Resource Management &amp; Organisatiegedrag van de Rijksuniversiteit Groningen. Ik onderzoek hoe teams kennis creëren, verbinden en delen.</p>',
  '<p>感谢访问我的主页。我是格罗宁根大学人力资源管理与组织行为学系的助理教授，研究团队如何创造、连接和分享知识。</p>'),
 ('<p>I conduct both field and experimental studies, using social network analysis, multilevel modeling, and meta-analysis.</p>',
  '<p>Ik doe zowel veld- als experimenteel onderzoek en gebruik daarbij sociale-netwerkanalyse, multilevelmodellen en meta-analyse.</p>',
  '<p>我同时开展实地研究和实验研究，使用社会网络分析、多层次模型和元分析等方法。</p>'),
 ('>Read my full bio<', '>Lees mijn volledige bio<', '>阅读完整简介<'),
 ('<h3 style="margin-top:0">Contact</h3>', '<h3 style="margin-top:0">Contact</h3>', '<h3 style="margin-top:0">联系方式</h3>'),
 ('>Copy email<', '>Kopieer e-mailadres<', '>复制邮箱<'),

 # sub heroes
 ('data-decipher>Bio</h1><p>Who I am, where I trained, and how I serve the field.</p>',
  'data-decipher>Bio</h1><p>Wie ik ben, waar ik ben opgeleid en wat ik voor het vakgebied doe.</p>',
  'data-decipher>简介</h1><p>我是谁，在哪里求学，以及我如何服务学术界。</p>'),
 ('data-decipher>Research</h1><p>Team creativity, social networks, team information processing, star performers and idea selection. My name is in bold.</p>',
  'data-decipher>Onderzoek</h1><p>Teamcreativiteit, sociale netwerken, informatieverwerking in teams, sterspelers en ideeselectie. Mijn naam staat vetgedrukt.</p>',
  'data-decipher>研究</h1><p>团队创造力、社会网络、团队信息加工、明星员工与创意筛选。我的名字以粗体显示。</p>'),
 ('data-decipher>Practice</h1><p>What the research means at work: short videos for practitioners in different fields, and pieces written for the HRM &amp; OB blog of the University of Groningen.</p>',
  "data-decipher>Praktijk</h1><p>Wat het onderzoek betekent voor het werk: korte video's voor professionals in verschillende sectoren, en stukken voor de HRM &amp; OB-blog van de Rijksuniversiteit Groningen.</p>",
  'data-decipher>实践</h1><p>研究对工作意味着什么：为不同领域从业者制作的短视频，以及为格罗宁根大学人力资源管理与组织行为学博客撰写的文章。</p>'),
 ('data-decipher>Education</h1><p>Teaching by level: what each level is about, then the courses and their codes.</p>',
  'data-decipher>Onderwijs</h1><p>Onderwijs per niveau: waar elk niveau over gaat, en daarna de vakken met hun codes.</p>',
  'data-decipher>教学</h1><p>按层次介绍教学：先说明每个层次的重点，再列出课程名称和代码。</p>'),
 ('data-decipher>Personal</h1><p>Places, light and a few things seen along the way. Click a photo to enlarge it.</p>',
  "data-decipher>Persoonlijk</h1><p>Plekken, licht en een paar dingen die ik onderweg zag. Klik op een foto om hem te vergroten.</p>",
  'data-decipher>个人</h1><p>一些地方、光影，以及路上看到的风景。点击照片可以放大。</p>'),
 ('<p class="credit">Photo: Yingjie Yuan</p>', '<p class="credit">Foto: Yingjie Yuan</p>', '<p class="credit">照片：Yingjie Yuan</p>'),

 # bio
 ('<h2>Biography</h2><span class="meta">Groningen, NL</span>', '<h2>Biografie</h2><span class="meta">Groningen, NL</span>', '<h2>个人简介</h2><span class="meta">荷兰 格罗宁根</span>'),
 ('<p>I work as an Assistant Professor in the Department of Human Resource Management &amp; Organizational Behaviour, Faculty of Economics and Business, at the University of Groningen, the Netherlands, where I have been since 2016. I obtained my Ph.D. in Organizational Behavior from Erasmus University Rotterdam, the Netherlands, and spent a spring as a visiting scholar at Penn State University.</p>',
  '<p>Sinds 2016 ben ik universitair docent bij de vakgroep Human Resource Management &amp; Organisatiegedrag van de Faculteit Economie en Bedrijfskunde van de Rijksuniversiteit Groningen. Ik promoveerde in organisatiegedrag aan de Erasmus Universiteit Rotterdam en was een voorjaar gastonderzoeker aan Penn State University.</p>',
  '<p>自 2016 年起，我在荷兰格罗宁根大学经济与商学院人力资源管理与组织行为学系担任助理教授。我在荷兰鹿特丹伊拉斯谟大学获得组织行为学博士学位，并曾在宾夕法尼亚州立大学做过一个春季学期的访问学者。</p>'),
 ('<p>My primary research interests include team creativity and innovation, social network dynamics, team information processes, and knowledge transfer and diffusion. More recently I study star performers and idea selection: whose ideas a team picks up, and why.</p>',
  '<p>Mijn belangrijkste onderzoeksthema’s zijn teamcreativiteit en innovatie, de dynamiek van sociale netwerken, informatieprocessen in teams, en kennisoverdracht en -verspreiding. Recenter onderzoek ik sterspelers en ideeselectie: wiens ideeën een team oppakt, en waarom.</p>',
  '<p>我的主要研究兴趣包括团队创造力与创新、社会网络动态、团队信息过程，以及知识的转移与扩散。近来我也研究明星员工和创意筛选：团队会采纳谁的想法，以及原因。</p>'),
 ('<p>I conduct both field and experimental studies. My statistical skills include social network analysis, multilevel modeling, and meta-analysis.</p>',
  '<p>Ik doe zowel veld- als experimenteel onderzoek. Mijn statistische expertise omvat sociale-netwerkanalyse, multilevelmodellen en meta-analyse.</p>',
  '<p>我同时开展实地研究和实验研究。我擅长的统计方法包括社会网络分析、多层次模型和元分析。</p>'),
 ('aria-label="Research interests"', 'aria-label="Onderzoeksthema’s"', 'aria-label="研究兴趣"'),
 ('<li class="chip">Team creativity &amp; innovation</li>', '<li class="chip">Teamcreativiteit &amp; innovatie</li>', '<li class="chip">团队创造力与创新</li>'),
 ('<li class="chip">Social network dynamics</li>', '<li class="chip">Dynamiek van sociale netwerken</li>', '<li class="chip">社会网络动态</li>'),
 ('<li class="chip">Team information processes</li>', '<li class="chip">Informatieprocessen in teams</li>', '<li class="chip">团队信息过程</li>'),
 ('<li class="chip">Knowledge transfer &amp; diffusion</li>', '<li class="chip">Kennisoverdracht &amp; -verspreiding</li>', '<li class="chip">知识转移与扩散</li>'),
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
 ('<li><span>Vice-chair, Research Lab committee, Faculty of Economics and Business, University of Groningen</span></li>',
  '<li><span>Vicevoorzitter, Research Lab-commissie, Faculteit Economie en Bedrijfskunde, Rijksuniversiteit Groningen</span></li>',
  '<li><span>格罗宁根大学经济与商学院 Research Lab 委员会副主席</span></li>'),
 ('<li><span>Coordinator, CONINC interdisciplinary research center, University of Groningen</span></li>',
  '<li><span>Coördinator, interdisciplinair onderzoekscentrum CONINC, Rijksuniversiteit Groningen</span></li>',
  '<li><span>格罗宁根大学 CONINC 跨学科研究中心协调人</span></li>'),
 ('<li><span>Member, Faculty Council, Faculty of Economics and Business</span></li>',
  '<li><span>Lid, Faculteitsraad, Faculteit Economie en Bedrijfskunde</span></li>',
  '<li><span>经济与商学院院务委员会委员</span></li>'),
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
 ('<li class="chip">Team information processing</li>', '<li class="chip">Informatieverwerking in teams</li>', '<li class="chip">团队信息加工</li>'),
 ('<li class="chip">Knowledge transfer</li>', '<li class="chip">Kennisoverdracht</li>', '<li class="chip">知识转移</li>'),
 ('<h2>Publications</h2><span class="meta">2009 – Today</span>', '<h2>Publicaties</h2><span class="meta">2009 – nu</span>', '<h2>发表论文</h2><span class="meta">2009 – 至今</span>'),
 ('aria-label="Filter by type"', 'aria-label="Filteren op type"', 'aria-label="按类型筛选"'),
 ('<span class="skip">Search publications</span><input id="q" type="search" placeholder="Search title, co-author or journal" aria-label="Search publications">',
  '<span class="skip">Publicaties zoeken</span><input id="q" type="search" placeholder="Zoek op titel, co-auteur of tijdschrift" aria-label="Publicaties zoeken">',
  '<span class="skip">搜索论文</span><input id="q" type="search" placeholder="搜索标题、合作者或期刊" aria-label="搜索论文">'),

 # practice
 ('<h2>Research in motion</h2><span class="meta">Videos · coming soon</span>', "<h2>Onderzoek in beweging</h2><span class=\"meta\">Video's · binnenkort</span>", '<h2>动起来的研究</h2><span class="meta">视频 · 即将推出</span>'),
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
 ('<li class="chip">Organisational behaviour</li>', '<li class="chip">Organisatiegedrag</li>', '<li class="chip">组织行为</li>'),
 ('<li class="chip">People management</li>', '<li class="chip">Personeelsmanagement</li>', '<li class="chip">人员管理</li>'),
 ('<li class="chip">Work design</li>', '<li class="chip">Werkontwerp</li>', '<li class="chip">工作设计</li>'),
 ('<li class="chip">Team processes</li>', '<li class="chip">Teamprocessen</li>', '<li class="chip">团队过程</li>'),
 ('<li class="chip">Research skills</li>', '<li class="chip">Onderzoeksvaardigheden</li>', '<li class="chip">研究技能</li>'),
 ('<li class="chip">Behavioural science</li>', '<li class="chip">Gedragswetenschap</li>', '<li class="chip">行为科学</li>'),
 ('<li class="chip">Innovation</li>', '<li class="chip">Innovatie</li>', '<li class="chip">创新</li>'),
 ('<li class="chip">Research design</li>', '<li class="chip">Onderzoeksopzet</li>', '<li class="chip">研究设计</li>'),
 ('<h2>Supervision</h2>', '<h2>Begeleiding</h2>', '<h2>指导学生</h2>'),
 ('<li><span>PhD projects</span></li><li><span>Master theses</span></li>', '<li><span>Promotietrajecten</span></li><li><span>Masterscripties</span></li>', '<li><span>博士研究项目</span></li><li><span>硕士论文</span></li>'),
 ('<h2>Earlier teaching</h2>', '<h2>Eerder onderwijs</h2>', '<h2>以往教学</h2>'),
 ('>Erasmus University Rotterdam, 2013 to 2015<', '>Erasmus Universiteit Rotterdam, 2013 tot 2015<', '>鹿特丹伊拉斯谟大学，2013 至 2015 年<'),
 ('<small>Master</small>', '<small>Master</small>', '<small>硕士</small>'),
 ('<small>Bachelor</small>', '<small>Bachelor</small>', '<small>本科</small>'),
 ('Organisational Behaviour, workshops<', 'Organisational Behaviour, werkgroepen<', 'Organisational Behaviour，研讨课<'),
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
  'Journal article': 'Tijdschriftartikel', 'Book chapter': 'Boekhoofdstuk', 'Conference': 'Congres', 'Earlier work': 'Eerder werk', 'All': 'Alles',
  'Copy citation': 'Kopieer bronvermelding', 'No publications match. Clear the search or filters.': 'Geen publicaties gevonden. Wis de zoekterm of filters.',
  'with {0}': 'met {0}', '{0} of {1} items': '{0} van {1} items', 'clear filters': 'filters wissen', 'Showing all co-authors': 'Alle co-auteurs',
  '{0}: 1 item': '{0}: 1 item', '{0}: {1} items': '{0}: {1} items', 'Papers with {0} ({1}) · click again to clear': 'Artikelen met {0} ({1}) · klik nogmaals om te wissen',
  'Teams': 'Teams', 'Leadership': 'Leiderschap', 'Networking': 'Netwerken', 'Star performers': 'Sterspelers',
  'HRM & OB blog': 'HRM & OB-blog', 'Read on the blog': 'Lees op de blog', '{0} of {1} posts': '{0} van {1} blogs',
  'January 2021': 'Januari 2021', 'February 2020': 'Februari 2020', 'May 2019': 'Mei 2019', 'October 2018': 'Oktober 2018', 'June 2017': 'Juni 2017',
  'Healthcare': 'Zorg', 'Technology': 'Technologie', 'Education': 'Onderwijs', 'Public sector': 'Publieke sector', 'Creative industries': 'Creatieve sector', 'Finance': 'Financiële sector',
  'Watch': 'Bekijk', 'Coming soon': 'Binnenkort', '{0} · coming soon': '{0} · binnenkort', "The first videos are in production": "De eerste video's worden gemaakt",
  'Videos for {0} are on the way': "Video's voor de {0} komen eraan",
  'Each video takes one finding, such as how teams select ideas or why stars help or hurt, and shows what it means in a specific field.':
   'Elke video neemt één bevinding, zoals hoe teams ideeën kiezen of waarom sterspelers helpen of juist schaden, en laat zien wat die betekent in een specifieke sector.',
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
  'Journal article': '期刊论文', 'Book chapter': '书籍章节', 'Conference': '会议论文', 'Earlier work': '早期成果', 'All': '全部',
  'Copy citation': '复制引用', 'No publications match. Clear the search or filters.': '没有符合条件的论文。请清除搜索词或筛选条件。',
  'with {0}': '与 {0} 合作', '{0} of {1} items': '共 {1} 项，显示 {0} 项', 'clear filters': '清除筛选', 'Showing all co-authors': '显示全部合作者',
  '{0}: 1 item': '{0}：1 项', '{0}: {1} items': '{0}：{1} 项', 'Papers with {0} ({1}) · click again to clear': '与 {0} 合作的论文（{1}）· 再次点击取消',
  'Teams': '团队', 'Leadership': '领导力', 'Networking': '人脉网络', 'Star performers': '明星员工',
  'HRM & OB blog': 'HRM & OB 博客', 'Read on the blog': '在博客上阅读', '{0} of {1} posts': '共 {1} 篇，显示 {0} 篇',
  'January 2021': '2021 年 1 月', 'February 2020': '2020 年 2 月', 'May 2019': '2019 年 5 月', 'October 2018': '2018 年 10 月', 'June 2017': '2017 年 6 月',
  'Healthcare': '医疗健康', 'Technology': '科技', 'Education': '教育', 'Public sector': '公共部门', 'Creative industries': '创意产业', 'Finance': '金融',
  'Watch': '观看', 'Coming soon': '即将推出', '{0} · coming soon': '{0} · 即将推出', 'The first videos are in production': '首批视频正在制作中',
  'Videos for {0} are on the way': '面向{0}领域的视频即将推出',
  'Each video takes one finding, such as how teams select ideas or why stars help or hurt, and shows what it means in a specific field.':
   '每个视频围绕一项研究发现，例如团队如何筛选创意、明星员工为何有时助力有时拖累，并说明它对某个具体领域意味着什么。',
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
        html = re.sub(r'''(["'`(])(css|js|img|videos)/''', r'\1../\2/', html)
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
