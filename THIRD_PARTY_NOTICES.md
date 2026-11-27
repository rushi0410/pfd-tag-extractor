# Third-party notices

This tool does not bundle any third-party code. At run time the browser loads:

| Library | Version | License | Loaded from |
| --- | --- | --- | --- |
| [PDF.js](https://github.com/mozilla/pdf.js) (Mozilla) | 3.11.174 | Apache-2.0 | cdnjs.cloudflare.com |
| [Tesseract.js](https://github.com/naptha/tesseract.js) | 5.1.1 | Apache-2.0 | cdn.jsdelivr.net |

Tesseract.js additionally downloads its OCR engine and English language data (about 15 MB) the first time OCR runs. These files are fetched from a CDN by the library itself; the drawing you analyse is never uploaded.
