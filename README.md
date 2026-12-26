# ethanyen-nthu.github.io

My personal website: https://ethanyen-nthu.github.io

Plain HTML, CSS and a little JavaScript. The words and layout need no build step.

- Change words in `index.html`, colors and layout in `style.css`.
- The case studies in `work/` are written by `src/pages.py`. Change the words there, then run `python3 src/pages.py`.
- The Chinese page is `zh/index.html`. Its big headings use `fonts/dela-tc.woff2`, which only holds the characters on that page now.
- Ethan’s photo: `img/ethan.avif` is the small portrait. `img/hello-wide` and `img/hello-tall` are the big one, and each `-front` file is his hair cut out so the letters can sit behind it. Change them together.
- Pictures are in `img/`, 3D models in `models/`.
- `site.js` runs the scroll scenes: the cut, the sing-along line, the hammer, the map zoom and the picture that turns into a model.
- `src/globe.js`, `src/cup.js` and `src/spin.js` are the globe and 3D parts. Rebuild with `cd src && npm install && npm run build`.
- Taiwan land cover: 2023 classification, https://zenodo.org/records/14033363, CC BY 4.0, recolored.
- Push to `main` and GitHub Pages puts it live in about a minute.

The font is Familjen Grotesk (SIL Open Font License, see `FONT-LICENSE.txt`).
