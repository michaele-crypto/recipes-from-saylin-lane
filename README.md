# Recipes from Saylin Lane

The family cookbook, Vol. 2, as a web app.

- `site/` is what Render serves: `index.html`, the photos, the Home Screen manifest and icons, and the offline cache (`sw.js`).
- `source/` holds the master copy: the Word file, the recipe data (`recipes.json`, `search.json`), the page template and `build.py`, which writes `site/index.html`.

To update: edit the Word file or the data, run `python3 source/build.py`, commit and push. Render rebuilds the site automatically.
