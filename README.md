# Sam Miller | Application Security Portfolio

A static personal portfolio built with semantic HTML, CSS, and lightweight JavaScript.

- [Portfolio](https://sammiller.netlify.app/)
- [LinkedIn](https://www.linkedin.com/in/booleanmethods/)

The homepage presents general application security capabilities, independently completed academic and home-lab projects, a technical toolkit, and contact information. The three capability pages cover CI/CD security integration, vulnerability investigation and remediation, and security automation and software supply chain analysis.

## Privacy and content scope

Employment is identified only through ordinary professional-history information. The capability pages describe general methods and technologies. They do not describe confidential employer information, actual employer events, client code, internal artifacts, internal systems or operational metrics. Illustrations are conceptual examples, not representations of employer workflows. This portfolio is a personal website and does not represent any employer.

Personal and academic projects are clearly distinguished from professional experience. The server security assessment is a classroom lab; the public copy removes identifying lab screenshot details. The incident response plan is fictional academic coursework, not a real organization or event. Public capstone copies are redacted. Review any newly published project for privacy and disclosure permissions.

## Site files

- `index.html`: homepage
- `work-development.html`, `work-investigation.html`, `work-automation.html`: capability pages
- `profile.json`: machine-readable profile
- `assets/2026 Sam Miller Resume.pdf`: canonical public résumé
- `assets/`: public academic project artifacts, images, and icons
- `_headers`, `_redirects`, `robots.txt`, `sitemap.xml`: hosting configuration

The prior portfolio and older résumé are no longer included in the current site tree. They remain recoverable in prior Git commits. Existing Git history and previously deployed copies are not erased by this change.

## Local preview

Run `python -m http.server 8000` in the repository root and open `http://127.0.0.1:8000`. Netlify applies the hosting configuration on deployment. The interactive toolkit and D20 remain lightweight and use local JavaScript; the site does not require an external API or JavaScript framework.

## Accuracy

The résumé and website identify the scope of professional experience without claiming ownership of employer systems or promising specific outcomes. The Smart VIN Decoder is a solo semester project with basic input checks, NHTSA API requests, JSON parsing, and session-only lookup history. The academic incident response project identifies the fictional scenario and team-lead contribution.
