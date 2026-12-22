# PHCOSTAT — Cinematic Explorer Profile

This package contains the profile README, original SVG artwork and a GitHub Actions workflow.

## 1. Create or open the profile repository

Open https://github.com/new and create a **public** repository named exactly:

`phcostat`

If that repository already exists, use it. GitHub displays its README on your profile when the repository name matches your username.

## 2. Upload the files

Extract the ZIP and upload the contents (not the enclosing folder) to the root of `phcostat/phcostat`.

The structure should look like this:

```text
phcostat/
├── README.md
├── INSTALL.md
├── assets/
│   ├── hero.svg
│   ├── route-map.svg
│   ├── destinations.svg
│   ├── football.svg
│   ├── gaming.svg
│   ├── compass.svg
│   ├── footer.svg
│   └── activity.svg
├── scripts/
│   └── update_activity.py
└── .github/
    └── workflows/
        └── update-activity.yml
```

## 3. Commit to the `main` branch

Using GitHub's website:
1. Open the `phcostat` repository.
2. Choose **Add file → Upload files**.
3. Drag the extracted files and folders into the upload area.
4. Commit directly to `main`.

Or use Git:

```bash
git clone https://github.com/phcostat/phcostat.git
# Copy the extracted package contents into the cloned folder.
cd phcostat
git add .
git commit -m "Build cinematic profile README"
git push origin main
```

## 4. Enable the automatic activity panel

The workflow uses the built-in `GITHUB_TOKEN`; you do not need to create or paste a personal access token.

In the repository:
1. Open **Settings → Actions → General**.
2. Under **Workflow permissions**, allow **Read and write permissions**.
3. Save.
4. Open **Actions → Update profile field notes**.
5. Select **Run workflow** to test it.

The workflow also runs daily. It reads only recent public GitHub events. If GitHub's public Events API is temporarily unavailable or returns no events, the existing fallback panel remains in place.

## 5. Preview and customize

- Edit the copy in `README.md`.
- Replace the travel wishlist with places you have actually visited or genuinely want to visit.
- Edit the SVGs in `assets/` to change the colors, route, labels or illustrations.
- Keep the asset paths relative (`assets/name.svg`) so GitHub renders files from this repository.

## Notes and limitations

- GitHub profile READMEs support Markdown and embedded images, not arbitrary JavaScript execution. The visual motion is authored in SVG; animation behavior can vary by browser and GitHub's image renderer.
- The README uses a few external badge/icon services for optional technology icons. The main visual identity is stored in this repository.
- The activity panel is based on public events, not private contributions or a complete contribution count.
- The destinations and interests are editable editorial content, not verified travel history.
