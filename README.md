# Sam Miller | Application Security Portfolio

A static personal portfolio built with semantic HTML, CSS, and lightweight JavaScript.

- [Live Portfolio](https://sammiller.netlify.app/)
- [LinkedIn](https://www.linkedin.com/in/booleanmethods/)
- [Résumé (PDF)](https://sammiller.netlify.app/assets/Sam-Miller-Resume-2026.pdf)

The homepage presents general application security capabilities, independently completed academic and home-lab projects, an interactive 10-tool technical toolkit, education, and contact information. The three capability pages cover [CI/CD security integration](https://sammiller.netlify.app/work-development), [vulnerability investigation and remediation](https://sammiller.netlify.app/work-investigation), and [security automation and software supply chain analysis](https://sammiller.netlify.app/work-automation).

## Privacy and content scope

Employment is identified only through ordinary professional-history information. The capability pages describe general methods and technologies and omit confidential employer information, client code, internal artifacts, internal systems, and operational metrics. Illustrations are conceptual examples, not representations of employer workflows. This portfolio is a personal website and does not represent any employer.

Personal and academic projects are clearly distinguished from professional experience. The server security assessment is a classroom lab with identifying lab screenshot details removed in the public copy, and the incident response plan is redacted academic coursework for a fictional scenario.

## Repository layout

Netlify publishes from `dist/` (configured in `netlify.toml`), and the root site files mirror `dist/`:

- `dist/index.html`: homepage
- `dist/work-development.html`, `dist/work-investigation.html`, `dist/work-automation.html`: capability pages
- `dist/404.html`: custom 404 page
- `dist/profile.json`: machine-readable profile metadata
- `dist/assets/Sam-Miller-Resume-2026.pdf`: canonical one-page public résumé
- `dist/assets/og-card.png`: OpenGraph / social preview card
- `dist/assets/`: public academic project artifacts, images, and icons
- `dist/_headers`, `dist/_redirects`, `dist/robots.txt`, `dist/sitemap.xml`: hosting, CSP security headers, and redirect configuration
- `update_materials.py`: rebuilds the one-page résumé PDF (`output/pdf/Sam-Miller-Resume-2026.pdf`), plain-text copy, and preview image, then syncs the PDF into `dist/assets/`
- `verify_materials.py`: validates local links, anchors, `profile.json`, OpenGraph image, and one-page extractable résumé PDF
- `serve.py`: local static preview server for `dist/` with CSP headers and clean extensionless URL resolution

## Local preview & verification

Run the local preview server from the repository root:

```bash
python serve.py
```

Then open `http://127.0.0.1:8000`. To rebuild the résumé PDF or run site checks:

```bash
python update_materials.py
python verify_materials.py
```

Netlify applies the hosting headers and redirects from `dist/` on deployment. The interactive capability diagrams, toolkit selector, and D20 roll use lightweight local JavaScript with no external APIs or frameworks.
