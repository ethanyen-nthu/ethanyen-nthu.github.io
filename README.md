# ethanyen-nthu.github.io

My personal website: https://ethanyen-nthu.github.io

Plain HTML, CSS and a little JavaScript. The words and layout need no build step.

- Change words in `index.html`, colors and layout in `style.css`.
- Pictures are in `img/`, 3D models in `models/`.
- `src/world.js` is the block world behind the page (`KEYS` at the top says what appears where). `src/spin.js` is the 3D model viewer. Rebuild with `cd src && npm install && npm run build`.
- `src/bake.mjs` turns the 3D models, Taiwan’s land cover and the globe into blocks (`models/*.blocks`).
- Taiwan land cover: 2023 classification, https://zenodo.org/records/14033363, CC BY 4.0, simplified.
- Push to `main` and GitHub Pages puts it live in about a minute.

The font is Familjen Grotesk (SIL Open Font License, see `FONT-LICENSE.txt`).
