# Kim Dang — Portfolio 2026

Research, wearable design, physical prototypes, and community work.

## Site files

The complete static website is in `docs/`. It includes the homepage, project case studies, community galleries, photographs, fonts, and linked presentations. It does not require a package installation or a server backend.

## Update the site

- Edit project content in `build.py` and `portfolio_sections.py`.
- Edit community events and photo galleries in `community_events.py`.
- Edit styling in `docs/styles.css` and carousel behavior in `docs/app.js`.
- Put new photographs in `docs/assets/` and update their references in the content files.
- Run `python3 build.py` to regenerate the HTML and prepare its relative links for GitHub Pages.
- Commit and push the changes to `main`.

## GitHub Pages

Use **Settings → Pages → Deploy from a branch**, with branch **main** and folder **/docs**. The `.nojekyll` file lets GitHub publish the prepared static files directly.

This repository is a separate copy of the portfolio. Changes made on another hosting platform do not automatically sync here.
