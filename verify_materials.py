from pathlib import Path
from urllib.parse import unquote, urlsplit
from html.parser import HTMLParser
import json
import zipfile
from pypdf import PdfReader

root = Path(__file__).resolve().parent
site = root / "dist"
resume_name = "Sam-Miller-Resume-2026.pdf"


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        for key in ("href", "src"):
            if key in attrs:
                self.links.append(attrs[key])


def resolve_local(path_str, default_name):
    clean = unquote(path_str).lstrip("/")
    if not clean:
        return site / default_name
    candidate = site / clean
    if candidate.is_file():
        return candidate
    if not candidate.suffix:
        html_candidate = site / f"{clean}.html"
        if html_candidate.is_file():
            return html_candidate
    return candidate


for page_name in [
    "index.html",
    "work-investigation.html",
    "work-development.html",
    "work-automation.html",
    "404.html",
]:
    page_parser = Links()
    page_parser.feed((site / page_name).read_text(encoding="utf-8"))
    for link in page_parser.links:
        url = urlsplit(link)
        if url.scheme or url.netloc:
            continue
        if not url.path and url.fragment:
            assert url.fragment in page_parser.ids, (page_name, link)
            continue
        if link == "#":
            continue
        target = resolve_local(url.path, "index.html")
        assert target.is_file(), (page_name, link, target)
        if url.fragment:
            target_parser = Links()
            target_parser.feed(target.read_text(encoding="utf-8"))
            assert url.fragment in target_parser.ids, (page_name, link)

json.loads((site / "profile.json").read_text(encoding="utf-8"))
assert (site / "assets" / "og-card.png").is_file()

pdf = PdfReader(site / "assets" / resume_name)
assert len(pdf.pages) == 1
text = " ".join(pdf.pages[0].extract_text().split())
assert "January 2026" in text
assert "3.84/4.0" in text
assert "3.92" not in text
assert "Application Security Consultant (Contract)" in text
assert "August 2022 - December 2025" in text

sections = ["PROFESSIONAL SUMMARY", "EXPERIENCE", "TECHNICAL SKILLS", "PROJECTS", "EDUCATION"]
assert [text.index(section) for section in sections] == sorted(text.index(section) for section in sections)

for expected in [
    "Open to NYC & US Remote",
    "385-900-9297",
    "SJ.Miller2k@gmail.com",
    "Macy's Technology",
    "January 2026 - Present",
    "Kennesaw State University",
    "December 2025",
    "Upsilon Pi Epsilon",
    "Static Application Security Testing",
    "Software Composition Analysis",
    "Smart VIN Decoder",
    "Server Vulnerability Assessment",
]:
    assert expected in text, expected

assert (site / "assets" / resume_name).read_bytes() == (root / "output/pdf" / resume_name).read_bytes()

with zipfile.ZipFile(root / "sam-miller-netlify.zip", "w", zipfile.ZIP_DEFLATED) as archive:
    for item in site.rglob("*"):
        if item.is_file() and item.name not in {"layout-preview.html", "layout-preview.css", "macys-logo.svg"}:
            archive.write(item, item.relative_to(site))

with zipfile.ZipFile(root / "sam-miller-portfolio-source.zip", "w", zipfile.ZIP_DEFLATED) as archive:
    for item in site.rglob("*"):
        if item.is_file() and item.name not in {"layout-preview.html", "layout-preview.css", "macys-logo.svg"}:
            archive.write(item, item.relative_to(site))
    for name in ["README.md", "netlify.toml", "serve.py", "update_materials.py", "verify_materials.py"]:
        if (root / name).is_file():
            archive.write(root / name, name)

print("PASS: local assets and anchors; profile JSON; OG image; one-page extractable PDF; matching download; deployment and source ZIPs rebuilt.")
