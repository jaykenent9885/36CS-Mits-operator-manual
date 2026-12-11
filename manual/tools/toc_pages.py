"""Map each TOC heading id to the PDF page (counted from the first page) where its heading text appears."""
import html, json, re, subprocess, sys
src, pdf = sys.argv[1], sys.argv[2]
doc = open(src, encoding="utf-8").read()
toc = re.search(r'<nav id="TOC".*?</nav>', doc, re.S).group(0)
items = re.findall(r'<a href="#([^"]+)"[^>]*>(.*?)</a>', toc, re.S)
n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
pages = [subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), "-layout", pdf, "-"], capture_output=True, text=True).stdout for i in range(1, n + 1)]
norm = lambda s: re.sub(r"\s+", " ", s).strip().lower()
pages = [norm(p) for p in pages]
labels = [norm(html.unescape(re.sub(r"<[^>]+>", "", l))) for _, l in items]
toc_pages = [i for i, p in enumerate(pages) if sum(l in p for l in labels) >= 8]
out, start = {}, (max(toc_pages) + 1 if toc_pages else 1)  # skip cover and TOC pages
for hid, label in items:
    text = norm(html.unescape(re.sub(r"<[^>]+>", "", label)))
    for i in range(start, n):
        lines = pages[i]
        if text in lines:
            out[hid] = i + 1
            start = i
            break
json.dump(out, sys.stdout)
