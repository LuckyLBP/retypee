"""Every page on the site, its URL in each language, and where it sits in the menu."""

BASE = "https://retypee.se"
LASTMOD = "2026-11-18"          # bump when page content changes (it feeds sitemap.xml)

# id -> (kind, slug_sv, slug_en, libs)
#   kind "editor": the full editor (web/app.js) with its own landing copy
#   kind "tool":   a single-purpose tool page (web/tools/<id>.js)
#   kind "hub":    the list of all tools
#   libs: scripts a tool page needs, loaded in this order
PAGES = {
    "home":          ("editor", "",                              "",                           []),
    "change-text":   ("editor", "andra-text-i-pdf",              "change-text-in-pdf",         []),
    "replace-text":  ("editor", "ersatt-text-i-pdf",             "replace-text-in-pdf",        []),
    "no-upload":     ("editor", "redigera-pdf-utan-uppladdning", "edit-pdf-without-uploading", []),
    "invoice":       ("editor", "redigera-faktura-pdf",          "edit-invoice-pdf",           []),
    "merge":         ("tool",   "sla-ihop-pdf",                  "merge-pdf",                  ["pdf-lib", "pdfjs"]),
    "split":         ("tool",   "dela-pdf",                      "split-pdf",                  ["pdf-lib", "pdfjs", "fflate"]),
    "delete-pages":  ("tool",   "radera-sidor-pdf",              "delete-pdf-pages",           ["pdf-lib", "pdfjs"]),
    "extract-pages": ("tool",   "extrahera-sidor-pdf",           "extract-pdf-pages",          ["pdf-lib", "pdfjs"]),
    "rotate":        ("tool",   "rotera-pdf",                    "rotate-pdf",                 ["pdf-lib", "pdfjs"]),
    "jpg-to-pdf":    ("tool",   "jpg-till-pdf",                  "jpg-to-pdf",                 ["pdf-lib", "pdfjs"]),
    "pdf-to-jpg":    ("tool",   "pdf-till-jpg",                  "pdf-to-jpg",                 ["pdfjs", "fflate"]),
    "metadata":      ("tool",   "ta-bort-metadata-pdf",          "remove-pdf-metadata",        ["pdf-lib", "pdfjs", "engine"]),
    "redact":        ("tool",   "censurera-pdf",                 "redact-pdf",                 ["pdfjs", "engine"]),
    "page-numbers":  ("tool",   "lagg-till-sidnummer-pdf",       "add-page-numbers-to-pdf",    ["pdf-lib", "pdfjs"]),
    "watermark":     ("tool",   "vattenstampel-pdf",             "watermark-pdf",              ["pdf-lib", "pdfjs"]),
    "crop":          ("tool",   "beskar-pdf",                    "crop-pdf",                   ["pdf-lib", "pdfjs"]),
    "sign":          ("tool",   "signera-pdf",                   "sign-pdf",                   ["pdf-lib", "pdfjs"]),
    "organize":      ("tool",   "organisera-pdf",                "organize-pdf",               ["pdf-lib", "pdfjs"]),
    "compress":      ("tool",   "komprimera-pdf",                "compress-pdf",               ["pdfjs", "engine"]),
    "pdf-to-text":   ("tool",   "pdf-till-text",                 "pdf-to-text",                ["pdfjs"]),
    "protect":       ("tool",   "skydda-pdf",                    "protect-pdf",                ["pdfjs", "engine"]),
    "unlock":        ("tool",   "las-upp-pdf",                   "unlock-pdf",                 ["pdfjs", "engine"]),
    "compare":       ("tool",   "jamfor-pdf",                    "compare-pdf",                ["pdfjs"]),
    "ocr":           ("tool",   "ocr-pdf",                       "ocr-pdf",                    ["pdf-lib", "pdfjs", "tesseract"]),
    "fill-form":     ("tool",   "fyll-i-pdf-formular",           "fill-pdf-form",              ["pdf-lib", "pdfjs"]),
    "scan":          ("tool",   "skanna-till-pdf",               "scan-to-pdf",                ["pdf-lib"]),
    "blank":         ("tool",   "ta-bort-tomma-sidor-pdf",       "remove-blank-pages-from-pdf", ["pdf-lib", "pdfjs"]),
    "nup":           ("tool",   "flera-sidor-per-ark-pdf",       "multiple-pages-per-sheet-pdf", ["pdf-lib", "pdfjs"]),
    "resize":        ("tool",   "andra-sidstorlek-pdf",          "resize-pdf-pages",           ["pdf-lib", "pdfjs"]),
    "extract-images": ("tool",  "extrahera-bilder-ur-pdf",       "extract-images-from-pdf",    ["pdfjs", "engine"]),
    "repair":        ("tool",   "reparera-pdf",                  "repair-pdf",                 ["pdfjs", "engine"]),
    "flatten":       ("tool",   "platta-ut-pdf",                 "flatten-pdf",                ["pdfjs", "engine"]),
    "add-image":     ("tool",   "lagg-till-bild-i-pdf",          "add-image-to-pdf",           ["pdf-lib", "pdfjs"]),
    "header-footer": ("tool",   "sidhuvud-och-sidfot-pdf",       "add-header-and-footer-to-pdf", ["pdf-lib", "pdfjs"]),
    "text-to-pdf":   ("tool",   "text-till-pdf",                 "text-to-pdf",                ["pdf-lib"]),
    "remove-annots": ("tool",   "ta-bort-kommentarer-pdf",       "remove-comments-from-pdf",   ["pdfjs", "engine"]),
    "annotate":      ("tool",   "markera-och-rita-i-pdf",        "highlight-and-draw-on-pdf",  ["pdf-lib", "pdfjs"]),
    "properties":    ("tool",   "redigera-pdf-egenskaper",       "edit-pdf-properties",        ["pdf-lib", "pdfjs"]),
    "reverse":       ("tool",   "vand-ordning-pa-sidor-pdf",     "reverse-pdf-page-order",     ["pdf-lib", "pdfjs"]),
    "add-blank":     ("tool",   "lagg-till-tomma-sidor-pdf",     "add-blank-pages-to-pdf",     ["pdf-lib", "pdfjs"]),
    "booklet":       ("tool",   "skapa-hafte-av-pdf",            "make-booklet-from-pdf",      ["pdf-lib", "pdfjs"]),
    "autocrop":      ("tool",   "beskar-pdf-automatiskt",        "auto-crop-pdf",              ["pdf-lib", "pdfjs"]),
    "grayscale":     ("tool",   "gor-pdf-svartvit",              "convert-pdf-to-grayscale",   ["pdfjs", "engine"]),
    "png-to-pdf":    ("tool",   "png-till-pdf",                  "png-to-pdf",                 ["pdf-lib", "pdfjs"]),
    "pdf-to-png":    ("tool",   "pdf-till-png",                  "pdf-to-png",                 ["pdfjs", "fflate"]),
    "tools":         ("hub",    "verktyg",                       "tools",                      []),
}

# Menu and hub grouping (mirrors the usual PDF-tool menu).
CATEGORIES = [
    ("edit",     {"sv": "Redigera PDF",  "en": "Edit PDF"},     ["home", "fill-form", "annotate", "page-numbers", "header-footer", "watermark", "add-image", "sign"]),
    ("common",   {"sv": "Vanliga redigeringar", "en": "Common edits"}, ["change-text", "replace-text", "no-upload", "invoice"]),
    ("organize", {"sv": "Organisera PDF", "en": "Organize PDF"}, ["merge", "split", "delete-pages", "blank", "extract-pages", "rotate", "organize", "reverse", "add-blank"]),
    ("print",    {"sv": "Format och utskrift", "en": "Format and print"}, ["crop", "autocrop", "resize", "nup", "booklet", "grayscale", "compress"]),
    ("convert",  {"sv": "Omvandla", "en": "Convert"}, ["jpg-to-pdf", "png-to-pdf", "text-to-pdf", "scan", "pdf-to-jpg", "pdf-to-png", "pdf-to-text", "extract-images", "ocr"]),
    ("security", {"sv": "Skydd och reparation",  "en": "Security and repair"}, ["metadata", "properties", "redact", "flatten", "remove-annots", "protect", "unlock", "compare", "repair"]),
]

# Groups that are listed on the hub and in the footer but kept out of the header menu.
MENU_HIDDEN = {"common"}

OUTPUT_ORDER = list(PAGES)

# English pages Google may index. The rest of /en/ stays reachable (language switch, English
# browsers) but is `noindex` and left out of the sitemap while the domain has no authority:
# dozens of near-identical English tool pages on a new site make Google drop pages instead of
# keeping the strong ones. Every Swedish page is always indexable. Widen this set as links arrive.
INDEXED_EN = {"home", "tools", "change-text", "replace-text", "no-upload", "invoice",
              "redact", "metadata", "add-blank", "booklet"}


def indexable(pid, lang):
    return lang == "sv" or pid in INDEXED_EN

# Icons: Lucide (https://lucide.dev, ISC licence), fetched at this version into web/icons.svg by scripts/fetch_icons.py.
LUCIDE = "1.52.0"
ICON_OF = {
    "home": "file-pen-line", "change-text": "type", "replace-text": "replace", "no-upload": "shield-check", "invoice": "receipt",
    "merge": "merge", "split": "split", "delete-pages": "file-minus", "extract-pages": "file-output", "rotate": "rotate-cw",
    "jpg-to-pdf": "image-up", "png-to-pdf": "image-up", "pdf-to-jpg": "image-down", "pdf-to-png": "image-down",
    "metadata": "tags", "redact": "eraser", "page-numbers": "hash", "watermark": "droplets", "crop": "crop", "sign": "signature",
    "organize": "layout-grid", "compress": "shrink", "pdf-to-text": "text-select", "protect": "lock", "unlock": "lock-open",
    "compare": "diff", "ocr": "scan-text", "fill-form": "text-cursor-input", "scan": "camera", "blank": "file-x", "nup": "grid-2x2",
    "resize": "scaling", "extract-images": "images", "repair": "wrench", "flatten": "layers", "add-image": "image-plus",
    "header-footer": "panel-top", "text-to-pdf": "file-text", "remove-annots": "message-square-x", "annotate": "highlighter",
    "properties": "file-cog", "reverse": "arrow-down-up", "add-blank": "file-plus", "booklet": "book-open", "autocrop": "scan",
    "grayscale": "contrast", "tools": "blocks",
}

# Landing pages that run another page's script (the page's own text and strings still differ).
SCRIPT_OF = {"png-to-pdf": "jpg-to-pdf", "pdf-to-png": "pdf-to-jpg"}


def script(pid):
    return SCRIPT_OF.get(pid, pid)


def kind(pid):
    return PAGES[pid][0]


def slug(pid, lang):
    return PAGES[pid][1 if lang == "sv" else 2]


def path(pid, lang):
    """URL path with a trailing slash. Swedish at the root, English under /en/."""
    s = slug(pid, lang)
    if lang == "sv":
        return "/" + (s + "/" if s else "")
    return "/en/" + (s + "/" if s else "")


def url(pid, lang):
    return BASE + path(pid, lang)


def libs(pid):
    return PAGES[pid][3]
