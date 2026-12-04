# LATENT DAV — Interactive Research Presentation

This folder contains the approved **LATENT × Umm Al-Qura University** interactive research presentation for the NASA C-MAPSS FD001 analysis.

The website is packaged in **[LATENT_DAV_Public_Website.zip](LATENT_DAV_Public_Website.zip)**. It includes `index.html`, the styles, JavaScript visualizations, and local data and image assets. It is ready for static hosting.

[Open the published presentation](https://latent-dav-project.github.io/LATENT/)

## Open it locally

Download the ZIP, extract it, and follow the local launch instructions for the packaged website. Keep the files and `assets/` folder together; do not open `index.html` without its dependencies. Some browsers may restrict local file loading, so use a simple local HTTP server if needed.

For example, from inside the extracted folder:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000/` in your browser.

## Publish with GitHub Pages

The organization repository includes a manual publishing workflow at `.github/workflows/publish-latent-dav.yml`.

**Before publishing:** Obtain agreement from the team about repository visibility and verify the intended GitHub Pages access policy.

Once publication is approved, enable **GitHub Actions** as the Pages publishing source in **Settings → Pages** (if permitted by the organization and repository plan). Then visit **Actions → Publish LATENT DAV Presentation → Run workflow**, select `main`, and run it.

The workflow extracts this archive, verifies that `index.html` is present, and deploys the static site. It does **not** run automatically while the repository is being prepared for release.

The [final analysis notebook](https://github.com/Latent-DAV-project/LATENT/blob/main/notebooks/LATENT_Final.ipynb) is the scientific source of truth. Do not replace it with presentation data.
