"""Imposisi saddle-stitch: halaman 90x130 mm -> spread 180x130 mm siap cetak bolak-balik."""
import sys
from pypdf import PdfReader, PdfWriter, Transformation, PageObject
src, dst = sys.argv[1], sys.argv[2]
r = PdfReader(src); n = len(r.pages); assert n % 4 == 0, n
w = float(r.pages[0].mediabox.width); h = float(r.pages[0].mediabox.height)
order = []
for i in range(n // 2):
    l, rr = (n - i, i + 1) if i % 2 == 0 else (i + 1, n - i)
    order.append((l, rr))
out = PdfWriter()
for l, rr in order:
    sp = PageObject.create_blank_page(width=2 * w, height=h)
    sp.merge_transformed_page(r.pages[l - 1], Transformation())
    sp.merge_transformed_page(r.pages[rr - 1], Transformation().translate(w, 0))
    out.add_page(sp)
out.write(dst); print(order)
