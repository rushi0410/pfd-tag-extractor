# PFD / P&ID Tag Extractor

A browser tool that reads a process flow diagram or P&ID (PDF or image, including scans) and returns only the **tags**, such as `TT-101` or `PI-106A`, as a clean list you can copy or download as CSV. The drawing is processed in your browser and is never uploaded.

![PFD / P&ID Tag Extractor](docs/screenshot.png)

## Features

- Reads the PDF text layer when there is one, or runs OCR on scanned and black-and-white drawings
- Joins tags split across lines or words (`P-` + `101`) and instrument bubbles that stack the function over the number (`FIC` / `101` becomes `FIC-101`)
- Optionally reads vertical text and strips long drawing lines before OCR
- Finds instrument bubbles (circles) and reads the text inside them
- Repairs common OCR slips before matching (for example the letter `O` read inside a number)
- Results table with tag, type, quantity, page and confidence; click a row to see it on the drawing, click `×` to delete a false hit
- Drag a box on the drawing to **exclude a region** such as the title block or notes
- Copy the tag list or download `tags.csv`
- Multi-page PDFs with a page selector and zoom

## Quick start

Pick one:

1. **Use it online:** https://YOUR-USERNAME.github.io/pfd-tag-extractor/
2. **Download it:** get `pfd-tag-extractor.html` from the [latest release](../../releases/latest) and double-click it
3. **Clone the repo** and open `index.html`

> **Internet connection needed.** The page loads PDF.js and Tesseract.js from a CDN, and the first OCR run downloads about 15 MB of OCR engine and English language data. Your drawing is not sent anywhere. See [Privacy](#privacy).

Chrome or Edge are recommended.

### Try it with the sample drawing

1. Open the tool and choose `examples/sample-pid.pdf`.
2. Leave **Source** on "Text layer, else OCR" and click **Extract tags**.
3. You should get 8 tags: `FI-105`, `FT-102`, `PI-106A`, `PT-103`, `PT-108B`, `TI-104`, `TT-101`, `TT-107`. Items such as `P-101A`, `DN50` and `REV A` are deliberately ignored.

The sample drawing is synthetic.

## Settings

| Setting | Default | What it does |
| --- | --- | --- |
| Source | Text layer, else OCR | Use the PDF text when present; "Always OCR" forces OCR (use this for scans or when the text layer is unreliable) |
| Min confidence | 0 | Hide hits below this OCR confidence (0 to 100) |
| Render width (px) | 7000 | Width the page is rendered at before OCR. Higher reads small text better but is slower and uses more memory |
| OCR tile (px) | 2000 | Size of the tiles the page is cut into for OCR |
| Also read vertical text | on | Runs an extra rotated pass (slower) |
| Strip lines longer than | 70 px | Removes long lines that touch text and confuse OCR |
| Read instrument bubbles | on, radius 45 to 120 px | Finds circles and reads the stacked text inside |

Amber boxes on the drawing mark low-confidence hits (confidence below 70); check those first.

## Defining what counts as a tag

The tag format is set in the `CONFIG` block at the top of the script in `index.html`. Patterns are tested in order and the first match decides the **Type** column.

```js
const CONFIG = {
  patterns: [
    { type: 'Equipment',  re: /^(TT|FT|PT|TI|FI|PI)-\d{3,4}[A-H]{0,2}$/ },
  ],
  blacklist: /^(DN|NPS|REV|[DO]WG|SHT|SH|NO|ID|OD)-?\d+/,   // look like tags but are not
  stackJoiner: '-',                                          // FIC / 101 -> FIC-101
  fixes: [ [/^PL(?=-)/, 'PI'], [/^TOC(?=-)/, 'C'] ]          // OCR repairs applied before matching
};
```

The shipped pattern only recognises `TT`, `FT`, `PT`, `TI`, `FI` and `PI` tags (the source marks this as temporary). Add your own lines to `patterns` for other prefixes, for example:

```js
{ type: 'Controller', re: /^(TIC|FIC|PIC|LIC)-\d{3,4}[A-H]?$/ },
{ type: 'Pump',       re: /^P-\d{3}[A-H]?$/ },
```

Text is upper-cased and cleaned before matching, so write patterns against clean text such as `PIC-101` or `P-101A`.

## Output

**Copy** puts one tag per line on the clipboard. **Download CSV** saves `tags.csv`:

```csv
Tag,Type,Qty,Pages,MinConfidence
FI-105,Equipment,1,"1",100
FT-102,Equipment,1,"1",100
```

## Tips for better results

- Use "Always OCR" for scans, and raise **Render width** if small tags are missed.
- Drag over the title block, revision table and notes to exclude them.
- Add false positives to `blacklist` and recurring misreads to `fixes`.
- Raise **Min confidence** to cut noise, lower it to catch faint tags.

## Privacy

The drawing is read and analysed locally and is never uploaded. The page does load code and OCR data from public CDNs ([cdnjs](https://cdnjs.com) for PDF.js, [jsDelivr](https://www.jsdelivr.com) for Tesseract.js and its language data), so the CDN providers can see that your browser fetched those files, but not your drawing. Third-party libraries are listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Limitations

- English OCR only.
- OCR accuracy depends on drawing quality; always review the result against the drawing.
- Needs an internet connection (see above). Bundling the libraries for fully offline use is a possible future improvement.

## Development

The tool is one file, so there is no build step.

```bash
git clone https://github.com/YOUR-USERNAME/pfd-tag-extractor.git
cd pfd-tag-extractor
python scripts/check_syntax.py   # syntax-checks the inline JavaScript (needs Node.js)
```

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) © 2026 Rushikesh Amale
