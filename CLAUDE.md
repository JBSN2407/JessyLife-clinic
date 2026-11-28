# JessyLife website: notes for Claude Code

Static site for JessyLife Physiotherapy and Rehabilitation Clinic (Achimota, Accra), deployed
to GitHub Pages by `.github/workflows/static.yml`.

- Hand-built pages: `index.html`, `S.html` (services), `jessylife-patient-stories.html`.
- Generated pages: `clinic/` and `blog/`, built from `content/` by `python3 tools/build_site.py`.
  Edit the Markdown or `tools/build_site.py`, never the generated HTML. See `tools/README.md`.
- Brand: "JessyLife"; full name "JessyLife Physiotherapy and Rehabilitation Clinic" or "JessyLife Clinic".
- Contact: +233 20 130 0714, WhatsApp https://wa.me/233201300714. Use only these.
- Articles: author "Dr Stancey, PharmD"; clinical sign-off "Dr Stancey Yeboah, PharmD"; reviewed by "PT Mohammed".
- Health content rules: no guaranteed outcomes or fixed recovery timelines; emergency signs point to
  emergency care; no advice to start/stop/change medicines; home visits are "subject to location,
  clinical suitability and availability"; never invent staff, credentials, prices, testimonials or statistics.
- Keep the shared footer, light/dark auto theme and WhatsApp button consistent across all pages.
