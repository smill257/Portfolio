# Sam Miller | Application Security Portfolio

A static personal portfolio built with semantic HTML, CSS, and lightweight JavaScript.

- [Live Portfolio](https://sammiller.netlify.app/)
- [LinkedIn](https://www.linkedin.com/in/booleanmethods/)
- [Résumé (PDF)](https://sammiller.netlify.app/assets/Sam-Miller-Resume-2026.pdf)

The homepage presents general application security capabilities, independently completed academic and home-lab projects, an interactive 10-tool technical toolkit, education, and contact information. The three capability pages cover CI/CD security integration (`/work-development`), vulnerability investigation and remediation (`/work-investigation`), and security automation and software supply chain analysis (`/work-automation`).

## Privacy and content scope

Employment is identified only through ordinary professional-history information. The capability pages describe general methods and technologies. They do not describe confidential employer information, actual employer events, client code, internal artifacts, internal systems, or operational metrics. Illustrations are conceptual examples, not representations of employer workflows. This portfolio is a personal website and does not represent any employer.

Personal and academic projects are clearly distinguished from professional experience. The server security assessment is a classroom lab; the public copy removes identifying lab screenshot details. The incident response plan is fictional academic coursework, not a real organization or event. Public capstone copies are redacted. Review any newly published project for privacy and disclosure permissions.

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
- `update_materials.py`: rebuilds the one-page résumé PDF (`output/pdf/Sam-Miller-Resume-2026.pdf`), plain-text copy, and preview image, then copies the PDF into `dist/assets/`
- `verify_materials.py`: validates local links, anchors, `profile.json`, OpenGraph image, and one-page extractable résumé PDF, and rebuilds deployment ZIPs
- `serve.py`: local static preview server for `dist/` with CSP headers and clean extensionless URL resolution

The prior portfolio and older résumé are no longer included in the current site tree. They remain recoverable in prior Git commits. Existing Git history and previously deployed copies are not erased by this change.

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

## Accuracy

The résumé and website identify the scope of professional experience without claiming ownership of employer systems or promising specific outcomes. The Smart VIN Decoder is a solo semester project with basic input checks, NHTSA API requests, JSON parsing, and session-only lookup history. The academic incident response project identifies the fictional scenario and team-lead contribution.
