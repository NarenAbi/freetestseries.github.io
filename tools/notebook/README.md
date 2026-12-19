# Handwritten-style notebook (Notes tab → 📖 Notebook)

`build.sh` turns `content.html` into the A5 notebook PDF and the page images the flipbook shows:

```
tools/notebook/build.sh        # run from the repository root
```

Output: `notes/circuits/circuits-notes.pdf` and `notes/circuits/pages/001.webp …`.
If the page count changes, update `pages:` in the `book` field of `data/notes/index.js`.

- `content.html` – the notes. Each top-level block is placed on a page by the paginator in `book.html`;
  long lists and tables continue on the next page. Block styles: `.box.f` formula, `.box.star` frequently asked,
  `.box.der` derivation, `.rem` remember, `.trap` common mistake, `.tip` exam tip, `<mark>` highlights,
  `.fig[data-fig=name]` hand-drawn figure.
- `figs.js` – the sketched graphs and circuits (drawn with rough.js from exact formulas).
- Fonts (all SIL Open Font License, from Google Fonts): Kalam, Caveat, Yomogi, Noto Sans Math.
  rough.js is MIT licensed. Avoid characters the fonts lack (✓ ✗ ⁿ subscript digits): use `<sub>`/`<sup>`.

Contents page and chapter map: the paginator adds a printed "Contents · Chapter map" page after the reading guide,
a coloured chapter tab on the page edge of every page, and writes `notes/<slug>/toc.json` (chapters, topics and their
pages). The reader (`js/notebook.js`) uses toc.json for the 📑 Chapters panel, topic search, the chapter bar and bookmarks.
Pages render at 200 dpi (set DPI=150 for smaller files); after a rebuild, update `pages`, `w` and `h` in `data/notes/index.js`.
