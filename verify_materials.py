from pathlib import Path
from urllib.parse import unquote, urlsplit
from html.parser import HTMLParser
import json
import zipfile
from pypdf import PdfReader

root = Path(__file__).resolve().parent
site = root / 'dist'
class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs: self.ids.add(attrs['id'])
        for key in ('href', 'src'):
            if key in attrs: self.links.append(attrs[key])
parser = Links()
parser.feed((site / 'index.html').read_text(encoding='utf-8'))
for link in parser.links:
    if link.startswith('#'):
        assert link == '#' or link[1:] in parser.ids, link
    elif not link.startswith(('https:', 'http:', 'mailto:', 'tel:')):
        assert (site / unquote(link)).is_file(), link
json.loads((site / 'profile.json').read_text(encoding='utf-8'))
for name in ['work-investigation.html', 'work-development.html', 'work-automation.html']:
    page_parser = Links()
    page_parser.feed((site / name).read_text(encoding='utf-8'))
    for link in page_parser.links:
        url = urlsplit(link)
        if url.scheme or url.netloc:
            continue
        target = site / unquote(url.path or name)
        assert target.is_file(), (name, link)
        if url.fragment:
            target_parser = Links()
            target_parser.feed(target.read_text(encoding='utf-8'))
            assert url.fragment in target_parser.ids, (name, link)
pdf = PdfReader(site / 'assets' / '2026 Sam Miller Resume.pdf')
assert len(pdf.pages) == 1
assert 'January 2026' in pdf.pages[0].extract_text()
assert '3.84/4.0' in pdf.pages[0].extract_text()
assert '3.92' not in pdf.pages[0].extract_text()
assert 'Application Security Consultant (Contract)' in pdf.pages[0].extract_text()
assert 'August 2022 - December 2025' in pdf.pages[0].extract_text()
text = ' '.join(pdf.pages[0].extract_text().split())
sections = ['PROFESSIONAL SUMMARY', 'EXPERIENCE', 'TECHNICAL SKILLS', 'PROJECTS', 'EDUCATION']
assert [text.index(section) for section in sections] == sorted(text.index(section) for section in sections)
for expected in ['385-900-9297', 'SJ.Miller2k@gmail.com', "Macy's Technology", 'January 2026 - Present', 'Kennesaw State University', 'December 2025', 'Static Application Security Testing', 'Software Composition Analysis', 'Smart VIN Decoder', 'Server Vulnerability Assessment']:
    assert expected in text, expected
assert (site / 'assets' / '2026 Sam Miller Resume.pdf').read_bytes() == (root / 'output/pdf/2026 Sam Miller Resume.pdf').read_bytes()
with zipfile.ZipFile(root / 'sam-miller-netlify.zip', 'w', zipfile.ZIP_DEFLATED) as archive:
    for item in site.rglob('*'):
        if item.is_file() and item.name not in {'layout-preview.html', 'layout-preview.css', 'macys-logo.svg'}: archive.write(item, item.relative_to(site))
with zipfile.ZipFile(root / 'sam-miller-portfolio-source.zip', 'w', zipfile.ZIP_DEFLATED) as archive:
    for item in site.rglob('*'):
        if item.is_file() and item.name not in {'layout-preview.html', 'layout-preview.css', 'macys-logo.svg'}: archive.write(item, item.relative_to(root))
    for name in ['README.md', 'netlify.toml', 'serve.py', 'update_materials.py', 'verify_materials.py', 'RESUME-REVIEW.md']:
        archive.write(root / name, name)
print('PASS: local assets and anchors; profile JSON; one-page extractable PDF; matching download; deployment and source ZIPs rebuilt.')
