"""Gives every page the shared OutdoorHaulers look: the stylesheet link and the site header.
It also turns "View at STORE" on product links into "Buy".
Safe to run again. Runs in .github/workflows/product-carousel.yml, so new blog posts get it too.
Help: https://docs.github.com/actions"""
import pathlib, re
CSS = '<link rel="stylesheet" href="/assets/look.css?v=1">'
L = [("/#rack-finder", "Rack finder"), ("/#load-calculator", "Load check"), ("/#checklist", "Packing list"), ("/gear", "All gear"), ("/blog/", "Guides"), ("/#contact", "Contact")]
links = "".join(f'<a href="{h}">{t}</a>' for h, t in L)
HEADER = ('<header class="oh"><a class="logo" href="/"><img src="/apple-touch-icon.png" width="34" height="34" alt="OutdoorHaulers logo">OutdoorHaulers</a>'
          f'<nav aria-label="Main">{links}</nav><details><summary>Menu</summary><div>{links}</div></details></header>')
if __name__ == "__main__":
    n = 0
    for p in sorted(pathlib.Path(".").rglob("*.html")):
        if any(x.startswith(".") for x in p.parts) or p.name.startswith("google"):
            continue
        s = p.read_text(encoding="utf-8")
        b = re.sub(r"View (?:at|on) (?:OUTFITR|VEVOR|Himiway|Redodo)(?: Affiliate Program)?(?=\s*(?:[→›»]\s*)?<)", "Buy", s)
        if b != s:
            s = b
            p.write_text(s, encoding="utf-8")
        if 'http-equiv="refresh"' in s or "<body" not in s or "look.css" in s:
            continue
        s = s.replace("</head>", CSS + "\n</head>", 1)
        s, k = re.subn(r'<header class="(?:header|site-header|bb-header)".*?</header>', lambda m: HEADER, s, count=1, flags=re.S)
        if not k:
            s = re.sub(r"(<body[^>]*>)", lambda m: m[1] + HEADER, s, count=1)
        p.write_text(s, encoding="utf-8")
        n += 1
    print("pages given the shared look:", n)
