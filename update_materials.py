"""Rebuild the canonical one-page resume PDF and plain-text copy."""
from pathlib import Path
import io
import shutil
import pymupdf

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "dist"
OUT = ROOT / "output" / "pdf"
OUT.mkdir(parents=True, exist_ok=True)

RESUME_FILENAME = "Sam-Miller-Resume-2026.pdf"
LEGACY_FILENAME = "2026 Sam Miller Resume.pdf"

backup = ROOT / "private-originals" / "resume-before-december-2026-update.pdf"
legacy_site_pdf = SITE / "assets" / LEGACY_FILENAME
if not backup.exists() and legacy_site_pdf.exists():
    backup.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(legacy_site_pdf, backup)

BULLETS = [
    "Design and maintain AppSec data lake architecture, schemas, and views in PostgreSQL on Cloud SQL for remediation tracking and ownership mapping, validated through peer and leadership design reviews.",
    "Develop API-driven Python Cloud Functions with pagination and duplicate checks, verifying collected data against GitLab while optimizing memory and runtime; partner with DevOps on cloud deployments, troubleshooting, and validation.",
    "Investigate potential false positives raised by GitLab or engineering teams, evaluating supporting evidence and application context to assess security risk and recommend next steps.",
    "Review exception requests, mitigation measures, and remediation plans; maintain automated tracking that keeps approved exceptions linked across changing vulnerability IDs, preserves approval history, and flags expired exceptions.",
    "Support GitLab CI/CD scanner integration and Snyk migration, partnering with engineers to resolve pipeline blocks and advance shift-left security for payment-card data, personal information, and key financial assets.",
    "Produce and present executive vulnerability and deprecated-dependency analyses for leadership, validating datasets with the team and explaining methodology and alignment with corporate priorities.",
    "Conduct exposure reviews for newly disclosed vulnerabilities across repositories and containers, applying CISA KEV, EPSS, and patch availability to help engineering teams prioritize remediation.",
]

SKILLS = [
    ("Application Security", "Vulnerability triage, finding investigation, remediation support, Secure SDLC, Static Application Security Testing (SAST), Software Composition Analysis (SCA), secret detection, container scanning, CycloneDX SBOMs"),
    ("Programming &amp; Data", "Python, Java, SQL, REST APIs, GraphQL, Bash, PowerShell, PostgreSQL, pandas, openpyxl, MCP/FastMCP"),
    ("Platforms &amp; Tools", "GitLab CI/CD, GitLab Ultimate, Snyk, Git, Linux, Google Cloud Run, Cloud SQL, Cloud Storage, Secret Manager, OneTrust, Bruno"),
]

CSS = """
body {
  font-family: "Times New Roman", Times, serif;
  font-size: 10.6pt;
  line-height: 1.28;
  color: #111111;
  margin: 0;
  padding: 0;
}
a, a:link, a:visited {
  color: #111111 !important;
  text-decoration: none !important;
}
.header {
  text-align: center;
  margin-bottom: 8pt;
}
.name {
  font-size: 20.5pt;
  font-weight: bold;
  line-height: 1.12;
  margin: 0 0 3pt 0;
}
.contact {
  font-size: 9.7pt;
  line-height: 1.3;
  margin: 0;
}
h2 {
  font-size: 10.6pt;
  font-weight: bold;
  letter-spacing: 0.35pt;
  margin: 9pt 0 4pt 0;
  padding-bottom: 1.5pt;
  border-bottom: 0.75pt solid #222222;
}
p {
  margin: 0 0 3.5pt 0;
}
table.row {
  width: 100%;
  border-collapse: collapse;
  margin: 0;
}
table.row td {
  padding: 0 0 1.5pt 0;
  vertical-align: baseline;
}
table.row td.right {
  text-align: right;
  white-space: nowrap;
}
.bold {
  font-weight: bold;
}
.italic {
  font-style: italic;
}
ul {
  margin: 2pt 0 3pt 0;
  padding-left: 14pt;
}
li {
  margin: 0 0 2.8pt 0;
}
.skill-line {
  margin: 0 0 2.8pt 0;
}
.project {
  margin: 0 0 4.5pt 0;
}
"""

bullets_html = "".join(f"<li>{b}</li>" for b in BULLETS)
skills_html = "".join(f'<p class="skill-line"><b>{label}:</b> {val}</p>' for label, val in SKILLS)

HTML = f"""<!doctype html>
<html lang="en">
<body>
  <div class="header">
    <p class="name">Sam Miller</p>
    <p class="contact">
      Marietta, GA (Open to NYC &amp; US Remote) | 385-900-9297 | SJ.Miller2k@gmail.com<br/>
      sammiller.netlify.app | linkedin.com/in/booleanmethods | github.com/smill257
    </p>
  </div>

  <h2>PROFESSIONAL SUMMARY</h2>
  <p>Application Security Consultant with hands-on experience in vulnerability triage, finding investigation, CI/CD security testing, and developer remediation support. Developed AppSec data lake architecture and Python cloud functions for vulnerability reporting, GRC exception tracking, and software supply chain analysis.</p>

  <h2>EXPERIENCE</h2>
  <table class="row">
    <tr>
      <td class="bold">Macy's Technology</td>
      <td class="right bold">January 2026 - Present</td>
    </tr>
    <tr>
      <td class="italic">Application Security Consultant (Contract)</td>
      <td class="right">Johns Creek, GA</td>
    </tr>
  </table>
  <ul>{bullets_html}</ul>

  <h2>TECHNICAL SKILLS</h2>
  {skills_html}

  <h2>PROJECTS</h2>
  <p class="project"><b>Server Vulnerability Assessment</b> (Academic Capstone)<br/>
  Assessed a lab server with Nmap and Greenbone; documented exposed services, scan evidence, risks, and hardening recommendations.</p>
  <p class="project"><b>Smart VIN Decoder</b> (Academic Project)<br/>
  Built a Python command-line app for NHTSA vehicle lookups, with input checks, REST API calls, JSON parsing, and lookup history for the current session.</p>

  <h2>EDUCATION</h2>
  <table class="row">
    <tr>
      <td class="bold">Kennesaw State University</td>
      <td class="right bold">August 2022 - December 2025</td>
    </tr>
    <tr>
      <td>B.B.A., Information Security &amp; Assurance, Magna Cum Laude</td>
      <td class="right">Kennesaw, GA</td>
    </tr>
  </table>
  <p>GPA: 3.84/4.0 | President's List (5x), Dean's List (1x) | Upsilon Pi Epsilon<br/>
  Study Abroad: USG Goes Global, London, Summer 2024</p>
</body>
</html>
"""

pdf_path = OUT / RESUME_FILENAME
story = pymupdf.Story(html=HTML, user_css=CSS)
mediabox = pymupdf.paper_rect("letter")
where = mediabox + (42, 32, -42, -32)

buf = io.BytesIO()
writer = pymupdf.DocumentWriter(buf)
page_count = 0
more = 1
while more:
    device = writer.begin_page(mediabox)
    more, _ = story.place(where)
    story.draw(device)
    writer.end_page()
    page_count += 1
writer.close()

# Set clean PDF metadata, add clickable URI link annotations, and write final PDF in one pass
doc = pymupdf.open(stream=buf.getvalue(), filetype="pdf")
page = doc[0]
PDF_LINKS = [
    ("SJ.Miller2k@gmail.com", "mailto:SJ.Miller2k@gmail.com"),
    ("sammiller.netlify.app", "https://sammiller.netlify.app/"),
    ("linkedin.com/in/booleanmethods", "https://www.linkedin.com/in/booleanmethods/"),
    ("github.com/smill257", "https://github.com/smill257"),
    ("Server Vulnerability Assessment", "https://sammiller.netlify.app/assets/server-security-assessment-public.pdf"),
    ("Smart VIN Decoder", "https://github.com/ksu-is/Smart-VIN-Decoder"),
]
for label, uri in PDF_LINKS:
    rects = page.search_for(label)
    assert rects, f"Missing link text in PDF: {label}"
    page.insert_link({"kind": pymupdf.LINK_URI, "from": rects[0], "uri": uri})

doc.set_metadata({
    "title": "Sam Miller - Application Security Consultant",
    "author": "Sam Miller",
    "subject": "Application Security Consultant Resume",
    "creator": "PyMuPDF",
})
doc.save(str(pdf_path), garbage=4, deflate=True)
doc.close()

tmp_cleanup = OUT / f".tmp-{RESUME_FILENAME}"
if tmp_cleanup.exists():
    tmp_cleanup.unlink()

assert page_count == 1, f"Expected 1 page, got {page_count}"

# Copy to dist/assets and clean up old space-named file
shutil.copy2(pdf_path, SITE / "assets" / RESUME_FILENAME)
if legacy_site_pdf.exists():
    legacy_site_pdf.unlink()

# Render preview PNG and write plain-text version
doc = pymupdf.open(str(pdf_path))
doc[0].get_pixmap(dpi=150).save(str(OUT / "resume-page-1.png"))
doc.close()

plain_lines = [
    "Sam Miller",
    "Marietta, GA (Open to NYC & US Remote) | 385-900-9297 | SJ.Miller2k@gmail.com",
    "sammiller.netlify.app | linkedin.com/in/booleanmethods | github.com/smill257",
    "",
    "PROFESSIONAL SUMMARY",
    "Application Security Consultant with hands-on experience in vulnerability triage, finding investigation, CI/CD security testing, and developer remediation support. Developed AppSec data lake architecture and Python cloud functions for vulnerability reporting, GRC exception tracking, and software supply chain analysis.",
    "",
    "EXPERIENCE",
    "Macy's Technology | January 2026 - Present",
    "Application Security Consultant (Contract) | Johns Creek, GA",
    *[f"- {b}" for b in BULLETS],
    "",
    "TECHNICAL SKILLS",
    *[f"{label.replace('&amp;', '&')}: {val}" for label, val in SKILLS],
    "",
    "PROJECTS",
    "Server Vulnerability Assessment (Academic Capstone)",
    "Assessed a lab server with Nmap and Greenbone; documented exposed services, scan evidence, risks, and hardening recommendations.",
    "Smart VIN Decoder (Academic Project)",
    "Built a Python command-line app for NHTSA vehicle lookups, with input checks, REST API calls, JSON parsing, and lookup history for the current session.",
    "",
    "EDUCATION",
    "Kennesaw State University | August 2022 - December 2025",
    "B.B.A., Information Security & Assurance, Magna Cum Laude | Kennesaw, GA",
    "GPA: 3.84/4.0 | President's List (5x), Dean's List (1x) | Upsilon Pi Epsilon",
    "Study Abroad: USG Goes Global, London, Summer 2024",
]
(OUT / "Sam Miller Resume.txt").write_text("\n".join(plain_lines) + "\n", encoding="utf-8")
print(f"Rebuilt {pdf_path.name} ({page_count} page) and synced to dist/assets/.")
