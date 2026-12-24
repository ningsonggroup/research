#!/usr/bin/env python3
"""Regenerate the Ning Song Research Group static website from content.json.
No Python dependencies are required.
"""
import json
from pathlib import Path
from html import escape as esc

ROOT=Path(__file__).resolve().parent
D=json.loads((ROOT/'content.json').read_text(encoding='utf-8'))
S=D['site']
E=lambda s: esc(str(s), quote=True)

NAV=[('index.html','Home'),('research.html','Research'),('people.html','People'),('publications.html','Publications'),('news.html','News'),('contact.html','Contact')]

def logo():
    return '<a class="brand" href="index.html" aria-label="Ning Song Research Group, home"><span class="brand-icon" aria-hidden="true">N</span><span><strong>Ning Song Research Group</strong><small>UNSW Sydney · Photovoltaics</small></span></a>'

def header(page):
    links=''.join(f'<a href="{url}" {"aria-current=\"page\"" if page==url else ""} class="{ "nav-contact" if url=="contact.html" else ""}">{label}</a>' for url,label in NAV)
    return f'''<a class="skip-link" href="#main">Skip to content</a><header class="site-header"><div class="container header-inner">{logo()}<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button><nav id="site-nav" class="nav-links" aria-label="Main navigation">{links}</nav></div></header>'''

def footer():
    links=''.join(f'<a href="{u}">{label}</a>' for u,label in NAV)
    return f'''<footer class="site-footer"><div class="container"><div class="footer-main"><div>{logo()}<p class="footer-intro">Materials, devices and ideas for a more sustainable solar-powered future.</p><p class="footer-intro">{E(S['school'])}<br>UNSW Sydney · Australia</p></div><div class="footer-nav"><h4>Explore</h4>{links}</div><div class="footer-contact"><h4>Connect</h4><p>School of Photovoltaic and Renewable Energy Engineering, UNSW Sydney</p><a href="mailto:{E(S['email'])}">{E(S['email'])}</a><p><a href="{E(S['pi_profile'])}" target="_blank" rel="noopener noreferrer">Official UNSW profile ↗</a></p></div></div><div class="footer-bottom"><span>© 2026 Ning Song Research Group. Academic website concept.</span><span>Research and publication information sourced from <a href="{E(S['pi_profile'])}" target="_blank" rel="noopener noreferrer">UNSW</a> and linked original sources. Updated Nov 2026.</span></div></div></footer>'''

def page(title,description,pagefile,body):
    return f'''<!doctype html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{E(description)}"><meta name="theme-color" content="#0d333a"><meta property="og:title" content="{E(title)} | Ning Song Research Group"><meta property="og:description" content="{E(description)}"><meta property="og:type" content="website"><title>{E(title)} | Ning Song Research Group</title><link rel="icon" type="image/svg+xml" href="assets/favicon.svg"><link rel="stylesheet" href="assets/styles.css"></head><body>{header(pagefile)}<main id="main">{body}</main>{footer()}<script src="assets/main.js" defer></script></body></html>'''

def eyebrow(t,light=False): return f'<span class="eyebrow {"light" if light else ""}">{E(t)}</span>'

def button(text,href,style='dark'):
    return f'<a class="btn btn-{style}" href="{E(href)}">{E(text)} <span class="arr" aria-hidden="true">↗</span></a>'

def link(text,href):
    return f'<a class="inline-link" href="{E(href)}">{E(text)} <span aria-hidden="true">↗</span></a>'

def masthead(label,title,description,current):
    return f'''<section class="page-hero"><div class="container"><div class="bread"><a href="index.html">Home</a><span>/</span>{E(current)}</div><div>{eyebrow(label)}</div><h1>{E(title)}</h1><p>{E(description)}</p></div></section>'''

def research_card(r):
    return f'''<a class="research-card" href="research.html#{E(r['id'])}"><div class="art"><img src="assets/{E(r['image'])}" alt="Abstract illustration of {E(r['title'])}" loading="lazy"></div><div class="research-content"><span class="number">RESEARCH AREA / {E(r['index'])}</span><h3>{E(r['title'])}</h3><p>{E(r['short'])}</p><span class="round-arrow" aria-hidden="true">↗</span></div></a>'''

def pub_feature(p):
    return f'''<article class="pub-feature"><div><div class="meta">{E(p['year'])} · {E(p['topic'])}</div><h3>{E(p['title'])}</h3><p class="journal">{E(p['journal'])}</p></div><a class="open" href="https://doi.org/{E(p['doi'])}" target="_blank" rel="noopener noreferrer">View publication <span aria-hidden="true">↗</span></a></article>'''

def news_card(n):
    return f'''<article class="news-card"><div class="meta">{E(n['date'])} <span>·</span> {E(n['category'])}</div><h3>{E(n['title'])}</h3><p>{E(n['summary'])}</p>{link('Read at '+n['source'],n['url'])}</article>'''

def home():
    research=''.join(research_card(r) for r in D['research'])
    # Curated homepage selection is independent of the full publications order.
    featured=''.join(pub_feature(p) for p in D['publications'] if p.get('featured'))
    latest=''.join(news_card(n) for n in D['news'][:2])
    content=f'''
    <section class="hero"><div class="container hero-grid"><div class="hero-copy">{eyebrow('School of Photovoltaic and Renewable Energy Engineering',True)}<h1>Science for a <em>solar-powered</em> world.</h1><p class="lead">Advancing efficient, affordable and durable photovoltaics through innovative materials, silicon solar cell technologies and scalable manufacturing.</p><div class="hero-actions">{button('Explore our research','research.html','primary')}{button('Meet the team','people.html','outline')}</div></div><div class="hero-visual"><img src="assets/hero-solar.svg" alt="Original illustration of silicon solar cell arrays and conductive grids"><div class="floating-note"><span>Our ambition</span><strong>Better solar technologies, from materials to modules.</strong></div></div></div><div class="hero-bottom"><div class="container"><div class="fact"><b>04</b><span>Research<br>directions</span></div><div class="fact"><b>06</b><span>Current researchers<br>and students</span></div><div class="fact"><b>UNSW</b><span>Based in<br>Sydney, Australia</span></div></div></div></section>
    <section class="section soft"><div class="container"><div class="section-top"><div>{eyebrow('What we do')}<h2>From fundamental science<br>to practical solar innovation.</h2></div><p>We connect materials discovery, device engineering, metallisation and module reliability to help build the next generation of photovoltaic technologies.</p></div><div class="research-grid">{research}</div></div></section>
    <section class="section"><div class="container"><div class="highlight"><div>{eyebrow('Research spotlight')}<h2>Rethinking the metal in solar cells.</h2><p>Our work on silver-lean screen printing and aluminium contact engineering explores promising approaches to reduce dependence on silver while maintaining high-performance silicon photovoltaics.</p>{link('Discover our metallisation research','research.html#metallisation')}</div><div class="highlight-art"><img src="assets/research-metallisation.svg" alt="Stylised printed metal grid on a solar cell" loading="lazy"><div class="highlight-stat"><b>80%</b><span>silver reduction reported in a 2025 TOPCon study</span></div></div></div></div></section>
    <section class="section soft"><div class="container"><div class="section-top"><div>{eyebrow('Selected works')}<h2>Research in focus.</h2></div>{link('Browse publications','publications.html')}</div><div class="publication-teaser">{featured}</div></div></section>
    <section class="section"><div class="container"><div class="section-top"><div>{eyebrow('Group updates')}<h2>Latest from the lab.</h2></div>{link('All news','news.html')}</div><div class="news-grid">{latest}</div></div></section>
    <section class="section" style="padding-top:0"><div class="container"><div class="cta-band"><div>{eyebrow('People behind the research',True)}<h2>Curious minds. Shared impact.</h2><p>Our team brings together researchers and students working across photovoltaic materials, solar cells, devices and reliability.</p></div>{button('Meet our people','people.html','primary')}</div></div></section>'''
    # Home count excludes PI: six current postdoctoral researchers and students.
    return page('Home','Ning Song Research Group at UNSW Sydney. Research in silicon solar cells, sustainable metallisation, photovoltaic materials and module reliability.','index.html',content)

def research_page():
    intro=masthead('Our research','Ideas that move solar forward.','From the structure of a contact to the reliability of a module, we explore the science and engineering needed for more efficient, affordable and sustainable photovoltaics.','Research')
    details=[]
    for r in D['research']:
        pills=''.join(f'<span class="pill">{E(t)}</span>' for t in r['topics'])
        cite=''
        if r['id']=='materials':cite='<p style="font-size:12px">See the <a href="https://arena.gov.au/projects/ai-accelerated-pv-material-discovery/" target="_blank" rel="noopener noreferrer" class="inline-link">ARENA project overview ↗</a></p>'
        details.append(f'''<article class="research-detail" id="{E(r['id'])}"><div class="detail-graphic"><img src="assets/{E(r['image'])}" alt="Original abstract scientific illustration for {E(r['title'])}" loading="lazy"></div><div class="detail-copy"><span class="detail-num">RESEARCH AREA {E(r['index'])}</span><h2>{E(r['title'])}</h2><p>{E(r['detail'])}</p><div class="topic-pills">{pills}</div>{cite}{link('Explore related publications','publications.html')}</div></article>''')
    body=intro+'<section class="section"><div class="container">'+''.join(details)+'</div></section>'
    return page('Research','Research areas of the Ning Song Research Group: silicon solar cells, metallisation, PV materials discovery and reliability.','research.html',body)

def initials(name):
    x=name.split()
    return ''.join(w[0] for w in x[:2]).upper()

def member_card(m):
    return f'''<article class="member"><div class="avatar" aria-hidden="true">{E(initials(m['name']))}</div><div><h3>{E(m['name'])}</h3><p>{E(m['role'])}</p></div></article>'''

def alumni_card(m):
    return f'''<article class="alumnus"><b>{E(m['name'])}</b><small>{E(m['role'])}</small></article>'''

def people():
    m=D['members']
    pi=m[0]
    sections=[]
    for title,sub,key in [('Postdoctoral researcher','Research staff','postdoc'),('PhD candidates','Doctoral researchers','phd'),("Master's thesis students",'Current thesis researchers','master')]:
        group=[x for x in m if x['category']==key]
        sections.append(f'<div class="group-label"><h2>{E(title)}</h2><span>{E(sub)}</span></div><div class="people-grid">'+''.join(member_card(x) for x in group)+'</div>')
    alumni_phd=[x for x in m if x['category']=='alumni_phd']
    alumni_ms=[x for x in m if x['category']=='alumni_master']
    body=masthead('Our people','The minds behind the work.','A research community of academics, postdoctoral researchers, students and alumni working to advance photovoltaic science and technology.','People')
    body+=f'''<section class="section"><div class="container">{eyebrow('Group leader')}<article class="pi-profile"><div class="pi-photo"><img src="{E(S['portrait_url'])}" alt="Dr Ning Song, official UNSW portrait" referrerpolicy="no-referrer"></div><div class="pi-profile-content">{eyebrow('Principal investigator')}<h2>Dr Ning Song</h2><span class="role-name">Senior Lecturer · UNSW Sydney</span><p>Dr Song leads research spanning silicon solar cell and module performance, metallisation, functional materials and reliability. Her work bridges fundamental photovoltaic science and practical challenges in solar manufacturing.</p>{link('UNSW academic profile',S['pi_profile'])}</div></article>{''.join(sections)}<div class="group-label" style="margin-top:65px"><h2>Alumni</h2><span>Our former students</span></div><p style="color:#678078;font-size:13px">PhD graduates</p><div class="alumni-grid">{''.join(alumni_card(x) for x in alumni_phd)}</div><p style="color:#678078;font-size:13px;margin-top:28px">Master's graduates</p><div class="alumni-grid">{''.join(alumni_card(x) for x in alumni_ms)}</div><p class="about-note">Team membership and study status supplied by the research group for this website draft. Individual portraits are not shown unless reliably sourced. Dr Song’s portrait is linked from her official UNSW profile.</p></div></section>'''
    return page('People','Meet the current researchers, PhD candidates, thesis students and alumni of the Ning Song Research Group at UNSW Sydney.','people.html',body)

def publications():
    years=sorted({x['year'] for x in D['publications']},reverse=True)
    tabs='<button data-year-filter="all" class="active" aria-pressed="true">All years</button>'+''.join(f'<button data-year-filter="{y}" aria-pressed="false">{y}</button>' for y in years)
    rows=[]
    for p in D['publications']:
        doi=p.get('doi')
        url='https://doi.org/'+doi if doi else p.get('url',S['publications_url'])
        source_label='DOI: '+doi if doi else 'View official record'
        note=f'<p class="pub-note">{E(p["note"])}</p>' if p.get('note') else ''
        kind=p.get('type','Journal article')
        year_label=str(p['year'])
        rows.append(f'''<article class="publication-row" data-year="{p['year']}"><div class="year">{year_label}</div><div><span class="pub-kind">{E(kind)}</span><h3><a href="{E(url)}" target="_blank" rel="noopener noreferrer">{E(p['title'])}</a></h3><p>{E(p['authors'])}</p><p><i>{E(p['journal'])}</i> · <a href="{E(url)}" target="_blank" rel="noopener noreferrer">{E(source_label)}</a></p>{note}<span class="topic">{E(p['topic'])}</span></div><a class="external" href="{E(url)}" target="_blank" rel="noopener noreferrer" aria-label="Open source for {E(p['title'])}">↗</a></article>''')
    n=len(D['publications'])
    body=masthead('Our publications','Knowledge, made public.',f'Explore {n} selected research outputs spanning 2021 onward: journal papers, a book chapter and conference presentations. Filter by year or search for a topic, title or author.','Publications')
    body+=f'''<section class="section"><div class="container"><div class="pub-summary"><div><strong>{n} research outputs</strong><span>2021 onward · publications and selected conference work</span></div><a href="{E(S['publications_url'])}" target="_blank" rel="noopener noreferrer">Full UNSW academic record ↗</a></div><div class="filterbar"><div class="year-tabs" role="group" aria-label="Filter publications by year">{tabs}</div><label class="search-box"><span class="searchicon" aria-hidden="true">⌕</span><input id="pub-search" type="search" placeholder="Search titles, authors or topics" aria-label="Search publications"></label></div><div class="publication-list">{''.join(rows)}</div><div class="empty-results" role="status">No publications match your search. Try another title or year.</div><p class="pub-footnote">This is a curated list of research outputs associated with Dr Ning Song, not a complete bibliography. The 2022 entries are a book chapter and a conference presentation rather than journal papers. The entry assigned to the 2027 journal volume was first made available online in October 2026. Bibliographic information was checked using UNSW academic records and linked publishers in November 2026. {link('View the full UNSW publication record',S['publications_url'])}.</p></div></section>'''
    return page('Publications','Journal articles, book chapter and selected conference outputs of the Ning Song Research Group, from 2021 onward.','publications.html',body)

def news():
    cards=''.join(news_card(n) for n in D['news'])
    body=masthead('News & updates','Discover what’s new.','Research milestones, recent publications and developments from the Ning Song Research Group and our collaborators.','News')
    body+=f'''<section class="section soft"><div class="container"><div class="section-top"><div>{eyebrow('Latest updates')}<h2>From the research community.</h2></div><p>Updates are linked to their original public sources so you can explore the research in context.</p></div><div class="news-grid">{cards}</div></div></section>'''
    return page('News','News and public research updates about the Ning Song Research Group at UNSW Sydney.','news.html',body)

def contact():
    body=masthead('Get in touch','Let’s explore what’s next.','We welcome enquiries from prospective students, academic collaborators and organisations interested in photovoltaic science and technology.','Contact')
    body+=f'''<section class="section"><div class="container contact-layout"><div>{eyebrow('Contact the group')}<h2>Research starts with a conversation.</h2><p>For enquiries about research, postgraduate study or potential collaboration, contact the group via Dr Ning Song’s official UNSW email.</p><div class="contact-item"><span>Email</span><a href="mailto:{E(S['email'])}">{E(S['email'])} ↗</a></div><div class="contact-item"><span>Institution</span><strong>UNSW Sydney</strong><br>{E(S['school'])}<br>Sydney, NSW, Australia</div><div class="contact-item"><span>Academic profile</span><a href="{E(S['pi_profile'])}" target="_blank" rel="noopener noreferrer">View Dr Ning Song at UNSW ↗</a></div></div><aside class="contact-box">{eyebrow('Join the conversation',True)}<h3>Interested in solar research?</h3><p>Tell us a little about your research interests, proposed project or collaboration idea, and include your background when making a prospective student enquiry.</p>{button('Email the group','mailto:'+S['email'],'primary')}<p class="about-note">The research group is based within UNSW’s School of Photovoltaic and Renewable Energy Engineering.</p></aside></div></section>'''
    return page('Contact','Contact the Ning Song Research Group, School of Photovoltaic and Renewable Energy Engineering, UNSW Sydney.','contact.html',body)

pages={
    'index.html':home(),
    'research.html':research_page(),
    'people.html':people(),
    'publications.html':publications(),
    'news.html':news(),
    'contact.html':contact(),
}
for name,html in pages.items():
    (ROOT/name).write_text(html,encoding='utf-8')
    print(f'Built {name}: {len(html):,} characters')
