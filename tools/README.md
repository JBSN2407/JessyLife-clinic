# JessyLife site tools

`build_site.py` turns the Markdown in `content/` into the Clinic and Health Education pages.

| Folder | What it holds |
|---|---|
| `content/clinic/*.md` | The 15 Clinic service pages → `clinic/<slug>/` |
| `content/blog/*.md` | The Health Education articles → `blog/<slug>/` |
| `images/covers/` | Cover illustrations (generated) |
| `assets/css/jl-pages.css` | Styling for Clinic and blog pages |

## Publishing
Edit or add a `.md` file, commit and push to `main`. GitHub Actions runs the builder and deploys
the site automatically. To preview on your own computer first:

```
pip install -r tools/requirements.txt
python3 tools/build_site.py
python3 -m http.server 8000      # then open http://localhost:8000/blog/
```

## Adding an article
1. Copy any file in `content/blog/` to a new name, e.g. `32_knee_replacement.md`.
2. Update the front matter: `title`, a unique `slug`, a `meta_description` of 140–160 characters
   ending in a full stop, a `category` (one of the nine on the blog page), `related_clinics`
   (Clinic slugs), and `icon` (a name from `tools/art.py`, which sets the cover illustration).
3. Write the article. Keep these section headings so the page layout recognises them:
   `## When to seek urgent medical attention`, `## How JessyLife's team may help`,
   `## Frequently asked questions` (each question as `### Question`),
   `## Explore related JessyLife articles` (links as `/blog/<slug>/`),
   `## References and further reading`.
4. Set `draft: true` to keep an unfinished page off the live site.

To use a real photo instead of the illustration, save it as `images/covers/<slug>.jpg`
(1200 × 630) and add `cover: images/covers/<slug>.jpg` to the front matter.
