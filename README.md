# Fresh IT Cooperative company site

Static site for https://freshitcooperative.com, served by GitHub Pages from the `main` branch.

## Editing

Pages are written in `_src/pages/`. The shared header, navigation and footer are defined once in `_src/site.json`. After a change, rebuild:

    python3 _src/build.py

That writes the HTML files at the repository root, plus `sitemap.xml` and `robots.txt`. Commit both the source and the built files. Styles are in `assets/site.css` and the small script in `assets/site.js`; the same two files are used by both FITC sites, so keep them in step.

## Notes

connect.html and internal-app.html are used by the QuickBooks connection and are not generated. Do not rename them, privacy.html, terms.html or contact.html, and keep assets/css/styles.css and assets/img/Logo0.png, which those two pages load.

Copy rules: US spelling, no client names and no prices without approval from Eddie.
