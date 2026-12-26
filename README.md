# ethanyen-nthu.github.io

The personal site of Ethan Yen 顏名宣, live at https://ethanyen-nthu.github.io.

Plain HTML, CSS and a little JavaScript. No framework and no tracking.

- All the words are in `src/build.py`. Change them there, then run `python3 src/build.py` to rebuild every page.
- `style.css` holds the look, with light and dark themes. `site.js` runs the theme button, the screen switcher and the copy button.
- `img/` holds the pictures. The `share-*.png` files are the previews shown when someone pastes a link.
- When you change `style.css` or `site.js`, raise `V` in `src/build.py` so browsers fetch the new version.

GitHub Pages publishes the `main` branch about a minute after each push.

The typeface is Familjen Grotesk (`FONT-LICENSE.txt`).
