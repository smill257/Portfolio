from pathlib import Path
import re
import json

root = Path(__file__).resolve().parent
site = root / 'dist'
html = (site / 'index.html').read_text(encoding='utf-8')
concept = (site / 'layout-preview.html').read_text(encoding='utf-8')
role = re.search(r'<div class="role">.*?</div></div><span>.*?</span></div>', concept, re.S).group()
cards = re.search(r'<section class="cards".*?</section>', concept, re.S).group()
routes = ['work-investigation.html', 'work-development.html', 'work-automation.html']
ids = ['scanning', 'migration', 'reporting']
for route, anchor in zip(routes, ids):
    cards = cards.replace('<article>', f'<article id="{anchor}">', 1)
    cards = cards.replace('href="#example"', f'href="{route}"', 1)
cards = cards.replace('<h2>', '<h3>').replace('</h2>', '</h3>')
cards = cards.replace('<article id="scanning">', '<article id="scanning"><span class="legacy-anchor" id="exceptions"></span>')
cards = cards.replace('<article id="reporting">', '<article id="reporting"><span class="legacy-anchor" id="dependencies"></span><span class="legacy-anchor" id="report-tools"></span>')
a = html.index('  <div class="employment">')
b = html.index('\n</section>', a)
html = html[:a] + '<div class="work-showcase">\n' + role + '\n' + cards + '\n<p class="showcase-note">Professional work summaries. Client code, findings, and internal artifacts stay private. Diagrams illustrate general workflows.</p>\n</div>' + html[b:]
html = html.replace('<link rel="stylesheet" href="styles.css">', '<link rel="stylesheet" href="styles.css">\n<link rel="stylesheet" href="work-showcase.css">')
(site / 'index.html').write_text(html, encoding='utf-8')

studies = [
    ('Understanding security findings', 'INVESTIGATION & JUDGMENT',
     'Researching vulnerabilities with engineers and reviewing the evidence behind remediation and exception decisions.', [
         ('The work', 'Scanner output needs application context. I research potential false positives raised by GitLab or engineering teams and review the supporting evidence to determine whether a finding represents a security risk.'),
         ('My contribution', 'I assess findings using engineering evidence, application context, and additional research, then recommend next steps. I also review security exception requests to assess whether mitigation measures and remediation plans are appropriate.'),
         ('Keeping exceptions connected', 'I built automated checks that keep approved exceptions linked to recurring findings when unique vulnerability IDs change. The workflows retain approval history and flag expired exceptions for review.'),
         ('Working with the team', 'Engineering teams provide their findings and context. My role is to research and triage that evidence, rather than assume that either the scanner result or the initial false-positive assessment is correct.'),
         ('Exposure and prioritization', 'I support exposure reviews for newly disclosed vulnerabilities through repository and container analysis. CISA KEV, EPSS, and available patches provide context for remediation priorities.')
     ], 'GitLab · Vulnerability research · Exception review · Python'),
    ('Bringing security into the workflow', 'SECURITY IN DEVELOPMENT',
     'Helping integrate CI/CD scanners, supporting a tool migration, and working through pipeline blockers with engineering teams.', [
         ('The work', 'I supported the move from Snyk to GitLab security tooling, helping bring security checks into the development workflow.'),
         ('My contribution', 'I helped integrate static analysis, dependency scanning, secret detection, and container scanning into GitLab CI/CD. My work included integration checks, developer walkthroughs, and support for scanner retirement.'),
         ('Working with engineers', 'I held meetings with engineering teams to support a shift-left approach while addressing corporate requirements for payment-card data, personal information, and key financial assets.'),
         ('Troubleshooting and validation', 'I help investigate merge requests blocked by security policies, using pipeline and finding context to distinguish security issues from scanner or policy conflicts. During the migration, I tested integrations and worked through changes with engineers.'),
         ('The purpose', 'The work supports security checks earlier in development and helps engineers understand findings, policy requirements, and the next steps needed to move work forward.')
     ], 'GitLab CI/CD · Snyk · SAST · SCA · Secret and container scanning'),
    ('Making security data useful', 'TOOLS & AUTOMATION',
     'Developing data lake architecture, cloud functions, and query tools to answer practical AppSec and leadership questions.', [
         ('The work', 'Security reports and leadership requests needed connected, validated data. A colleague proposed aggregating the data in PostgreSQL; I worked on the data lake architecture and the collection and reporting workflows.'),
         ('My contribution', 'I developed the architecture, schemas, and views using PostgreSQL on Cloud SQL, connecting findings, repositories, and engineering owners for remediation tracking. Regular reviews with a colleague and manager helped keep the design within scope.'),
         ('Collection and deployment', 'I wrote Python scripts using REST and GraphQL APIs, pagination, duplicate checks, and database transactions. The scripts became Google Cloud functions. I optimized memory use and execution time, and worked with DevOps on Terraform deployment pipelines, troubleshooting, and validation.'),
         ('Validation and leadership reporting', 'I compared collected vulnerability data with GitLab’s UI and worked with my team lead and colleagues to verify analysis. I presented the findings and validation methods to management and leadership, explaining how the data answered their requests and supported corporate priorities.'),
         ('Dependency context and query tools', 'I built CycloneDX SBOM collection and added package advisory, age, deprecation, and license information for dependency reviews. I also built Python/MCP lookup tools and Bruno API guides for repeatable team investigations.')
     ], 'Python · GraphQL / REST · PostgreSQL · Google Cloud · MCP · Bruno')
]
for route, (title, category, description, sections, tools) in zip(routes, studies):
    body = '\n'.join(f'<section class="case-section"><h2>{heading}</h2><p>{paragraph}</p></section>' for heading, paragraph in sections)
    page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{description}"><link rel="canonical" href="https://sammiller.netlify.app/{route}">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; connect-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'">
<title>{title} | Sam Miller</title><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="styles.css"><link rel="stylesheet" href="work-showcase.css"></head>
<body><a class="skip" href="#main">Skip to content</a><header class="site-header wrap"><a class="wordmark" href="index.html" aria-label="Sam Miller, home">sam miller<span>.</span></a><nav aria-label="Main navigation"><a href="index.html#work">All work</a><a href="index.html#projects">Projects</a><a href="index.html#contact">Contact</a></nav></header>
<main id="main" class="case-study wrap" tabindex="-1"><a class="case-back" href="index.html#work">← Back to AppSec in practice</a><header class="case-intro"><p class="eyebrow">{category}</p><h1>{title}</h1><p class="case-lede">{description}</p><p class="case-role">Macy’s Technology · Application Security Consultant (Contract) · January 2026 – Present</p><p class="case-tools">{tools}</p></header>
<div class="case-content">{body}</div><aside class="case-disclosure">A personal summary of professional experience. Client code, findings, internal artifacts, and operational metrics are omitted. This is not an official Macy’s publication or endorsement.</aside><nav class="case-next" aria-label="Other work">{''.join(f'<a href="{other}">{item[0]} →</a>' for other, item in zip(routes, studies) if other != route)}</nav></main>
<footer class="wrap"><span>Sam Miller · Application Security</span><a href="assets/2026%20Sam%20Miller%20Resume.pdf">Résumé</a></footer></body></html>'''
    (site / route).write_text(page, encoding='utf-8')
profile = json.loads((site / 'profile.json').read_text(encoding='utf-8'))
subjects = [x for x in profile['mainEntity']['subjectOf'] if x.get('genre') != 'Professional work summary']
for route, (title, category, description, sections, tools) in zip(routes, studies):
    subjects.append({'@type':'CreativeWork', 'name':title, 'genre':'Professional work summary', 'url':'https://sammiller.netlify.app/'+route, 'description':description})
profile['mainEntity']['subjectOf'] = subjects
(site / 'profile.json').write_text(json.dumps(profile, indent=2)+'\n', encoding='utf-8')
(site / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(f'  <url><loc>https://sammiller.netlify.app/{route}</loc></url>' for route in ['', *routes]) + '\n</urlset>\n', encoding='utf-8')
print('Created three portfolio cards and their detail pages.')
