# The TRVLER.co Magazine - Edition No. 02 (New Year)

Email template for beehiiv. Preview: https://raja-sheraz.github.io/magazine-edition-02/

- Subject: A New Year, A World of Adventures Ahead!
- Preview text: Thank you for being part of our journey. Here's to discovering more of the world together in 2027!

| File | What it is |
|---|---|
| `tools/build.py` | The source: words, links, photos. Writes `index.html`. |
| `tools/art.mjs` | Draws the pictures with text (hero, navy boxes, buttons), desktop 670px and phone 390px. |
| `tools/check.mjs` | Checks 10 widths, no-CSS and dark. |
| `index.html` | The preview page. Do not edit by hand. |
| `make-snippet.py` | Builds the two beehiiv files. Run `python3 -I tools/build.py && node tools/art.mjs && python3 -I make-snippet.py`. |
| `beehiiv-snippet.html` | Paste in the HTML snippet block. |
| `beehiiv-header-css.html` | Paste in Email header > Custom code. |
| `img/` | Images. A changed image always gets a new file name. |

- beehiiv: Width field 560 (the header CSS makes the email 670 wide), margin 0, padding 0, Keep colors Yes, Read online off, audience Email only.
- Link campaign: `utm_campaign=edition-02` (`issue-02` was used by Edition 01).
- After sending, never delete or rename anything in `img/`: inboxes load it from here.
