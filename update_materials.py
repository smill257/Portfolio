from pathlib import Path
import json
import re
import shutil

ROOT = Path(__file__).resolve().parent
site = ROOT / 'dist'
html = (site / 'index.html').read_text(encoding='utf-8')
updates = {
'reporting': (
'Build a security data lake',
'I developed the architecture for an AppSec data lake and Python cloud functions to collect security reports and metrics.',
'Gives engineers and leadership a consistent view of security work and remediation priorities.',
'I reviewed the design with a colleague and manager, checked collected data against its source, and worked with DevOps on deployment. I also optimized memory use and execution time for cloud functions.'),
'exceptions': (
'Keep exceptions connected to findings',
'I review security exception requests and their mitigation and remediation plans, and built workflows to track approved exceptions and expired approvals.',
'Keeps exception follow-up connected to the finding as scanner results change.',
'I normalize finding attributes to match recurring findings when unique vulnerability IDs change. Reconciliation preserves approval history and helps investigate policy conflicts that interrupt merge requests.'),
'report-tools': (
'Make security reports easier to query',
'I built Python and MCP tools to query security reports, look up repository context, review exception status, and investigate CVE exposure.',
'Makes recurring AppSec questions easier to answer and helps focus investigation.',
'Focused queries support SLA reviews, repository lookups, and vulnerability searches. I also document REST and GraphQL requests in Bruno collections so teammates can repeat common investigations.'),
'scanning': (
'Investigate findings and scanner behavior',
'I investigate false positives, scanner transitions, and security-policy conflicts, and support developers when merge requests are blocked.',
'Helps teams distinguish remediation work from scanner or policy issues.',
'I compare finding history, pipeline activity, and scanner changes to explain unexpected results. I also support zero-day exposure reviews and incident triage through repository searches, container analysis, and credential-remediation follow-up.'),
'dependencies': (
'Understand software supply chain risk',
'I built CycloneDX SBOM collection and dependency-health workflows to review package age, deprecation, advisories, and license information.',
'Adds lifecycle context to dependency inventories and remediation decisions.',
'Python collects SBOM artifacts through GitLab APIs and organizes snapshots for review. Package enrichment through deps.dev and OSV, alongside SPDX license normalization, helps make dependency evidence more consistent.'),
'migration': (
'Make security tools easier to adopt',
'I supported the Snyk-to-GitLab migration through integration validation, reporting, automation, and walkthroughs for embedded engineers.',
'Helps engineers understand scanner changes and act on relevant findings.',
'I support scanner retirement and finding reconciliation, document API workflows, and use CISA KEV, EPSS, and available fixes to add context to vulnerability prioritization.')}

work_order = ['reporting', 'scanning', 'exceptions', 'dependencies', 'migration', 'report-tools']
# Portfolio copy and structured profile data are maintained directly in dist/.
js = (site / 'app.js').read_text(encoding='utf-8').replace('Cloud storage for security reports and SBOM snapshots; SQL in BigQuery.', 'Cloud Run functions, Cloud SQL, and Cloud Storage for AppSec automation.').replace('Scheduled data collection, report-query tooling, and organized dependency evidence.', 'Scheduled security data pipelines, report-query tooling, and dependency snapshots.')
(site / 'app.js').write_text(js, encoding='utf-8')

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Flowable
from reportlab.lib.pagesizes import letter

out = ROOT / 'output' / 'pdf'
out.mkdir(parents=True, exist_ok=True)
backup = ROOT / 'private-originals' / 'resume-before-december-2026-update.pdf'
if not backup.exists():
    shutil.copy2(site / 'assets' / '2026 Sam Miller Resume.pdf', backup)
styles = {
    'name': ParagraphStyle('name', fontName='Times-Bold', fontSize=21, leading=24, alignment=TA_CENTER, spaceAfter=4),
    'contact': ParagraphStyle('contact', fontName='Times-Roman', fontSize=10, leading=12, alignment=TA_CENTER, spaceAfter=7),
    'heading': ParagraphStyle('heading', fontName='Times-Bold', fontSize=11, leading=14, spaceBefore=8, spaceAfter=5, keepWithNext=True),
    'body': ParagraphStyle('body', fontName='Times-Roman', fontSize=11, leading=13, spaceAfter=3),
    'bullet': ParagraphStyle('bullet', fontName='Times-Roman', fontSize=11, leading=13, leftIndent=12, firstLineIndent=0, bulletIndent=0, spaceAfter=3),
}
class ResumeLine(Flowable):
    def __init__(self, left, right, bold=False, italic=False):
        Flowable.__init__(self)
        self.left, self.right, self.bold = left, right, bold
        self.italic = italic
        self.height = 15
        self.keepWithNext = True
    def wrap(self, available_width, available_height):
        self.width = available_width
        return self.width, self.height
    def draw(self):
        self.canv.setFont('Times-Bold' if self.bold else 'Times-Italic' if self.italic else 'Times-Roman', 11)
        self.canv.drawString(0, 4, self.left)
        self.canv.setFont('Times-Bold' if self.bold else 'Times-Roman', 11)
        self.canv.drawRightString(self.width, 4, self.right)
story = []
source = []
def add(text, style='body'):
    bullet = style == 'bullet'
    story.append(Paragraph(text, styles[style], bulletText='\u2022' if bullet else None))
    source.append(('- ' if bullet else '') + re.sub('<[^>]+>', '', text.replace('<br/>', '\n')))
def row(left, right, bold=False, italic=False):
    story.append(ResumeLine(left, right, bold, italic))
    source.append(left + ' | ' + right)
add('Sam Miller', 'name')
add('Marietta, GA | 385-900-9297 | SJ.Miller2k@gmail.com<br/><link href="https://sammiller.netlify.app/">sammiller.netlify.app</link> | <link href="https://www.linkedin.com/in/booleanmethods/">linkedin.com/in/booleanmethods</link> | <link href="https://github.com/smill257">github.com/smill257</link>', 'contact')
add('PROFESSIONAL SUMMARY', 'heading')
add('Application Security Consultant with hands-on experience in vulnerability triage, finding investigation, CI/CD security testing, and developer remediation support. Developed AppSec data lake architecture and Python cloud functions for vulnerability reporting, GRC exception tracking, and software supply chain analysis.')
add('EXPERIENCE', 'heading')
row("Macy's Technology", 'January 2026 - Present', True)
row('Application Security Consultant (Contract)', 'Johns Creek, GA', italic=True)
bullets = [
'Designed AppSec data lake architecture, schemas, and views in PostgreSQL on Cloud SQL for remediation tracking and ownership mapping, with colleague and manager design reviews.',
'Built API-driven Python cloud functions with pagination and duplicate checks; verified data against GitLab and optimized memory and runtime. Worked with DevOps on Terraform deployments, troubleshooting, and validation.',
'Research potential false positives raised by GitLab or engineering teams. Review supporting evidence and application context to determine whether findings represent a security risk and recommend next steps.',
'Review exception requests, mitigation measures, and remediation plans. Built automated tracking that keeps approved exceptions linked to findings when unique vulnerability IDs change, retains approval history, and flags expired exceptions.',
'Helped integrate GitLab CI/CD scanners during the Snyk migration. Work with engineers on pipeline blocks and shift-left security, supporting requirements for payment-card data, personal information, and key financial assets.',
'Built analyses for leadership requests, including deprecated dependencies, and verified data with the team. Presented findings and validation methods, explaining how results addressed leadership priorities.',
'Support exposure reviews for newly disclosed vulnerabilities through repository and container analysis. Use CISA KEV, EPSS, and available patches to help teams prioritize remediation.',
]
for bullet in bullets: add(bullet, 'bullet')
add('TECHNICAL SKILLS', 'heading')
for text in [
'<b>Application Security:</b> Vulnerability triage, finding investigation, remediation support, Secure SDLC, Static Application Security Testing (SAST), Software Composition Analysis (SCA), secret detection, container scanning, CycloneDX SBOMs',
'<b>Programming &amp; Data:</b> Python, Java, SQL, REST APIs, GraphQL, Bash, PowerShell, PostgreSQL, pandas, openpyxl, MCP/FastMCP',
'<b>Platforms &amp; Tools:</b> GitLab CI/CD, GitLab Ultimate, Snyk, Git, Linux, Google Cloud Run, Cloud SQL, Cloud Storage, Secret Manager, OneTrust, Bruno'
]: add(text)
add('PROJECTS', 'heading')
add('<b><link href="https://sammiller.netlify.app/assets/server-security-assessment-public.pdf">Server Vulnerability Assessment</link></b> (Academic Capstone)<br/>Assessed a lab server with Nmap and Greenbone; documented exposed services, scan evidence, risks, and hardening recommendations.')
add('<b><link href="https://github.com/ksu-is/Smart-VIN-Decoder">Smart VIN Decoder</link></b> (Academic Project)<br/>Built a Python command-line app for NHTSA vehicle lookups, with input checks, REST API calls, JSON parsing, and lookup history for the current session.')
add('EDUCATION', 'heading')
row('Kennesaw State University', 'August 2022 - December 2025', True)
row('B.B.A., Information Security and Assurance, Magna Cum Laude', 'Kennesaw, GA')
add('GPA: 3.84/4.0 | President\'s List (5x), Dean\'s List (1x)<br/>Study Abroad: USG Goes Global, London, Summer 2024')
pdf = out / '2026 Sam Miller Resume.pdf'
SimpleDocTemplate(str(pdf), pagesize=letter, rightMargin=43, leftMargin=43, topMargin=32, bottomMargin=32, title='Sam Miller - Application Security Consultant', author='Sam Miller').build(story)
shutil.copy2(pdf, site / 'assets' / pdf.name)
(out / 'Sam Miller Resume.txt').write_text('\n\n'.join(source).replace('&amp;', '&'), encoding='utf-8')
print('Updated portfolio and resume.')

