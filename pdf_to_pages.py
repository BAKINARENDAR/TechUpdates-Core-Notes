import os
import sys
import fitz  # PyMuPDF

if len(sys.argv) < 3:
    print('Usage: python pdf_to_pages.py <FOLDER> "<PDF_PATH>" [prefix]')
    sys.exit(1)

folder = sys.argv[1].strip()
pdf_path = sys.argv[2].strip()
prefix = sys.argv[3].strip().lower() if len(sys.argv) > 3 else folder.lower()

if not os.path.isfile(pdf_path):
    print(f"PDF not found: {pdf_path}")
    sys.exit(1)

raw_base = f"https://raw.githubusercontent.com/BAKINARENDAR/TechUpdates-Core-Notes/main/{folder}/images"
img_dir = os.path.join(folder, "images")
md_path = os.path.join(folder, f"{prefix}.md")

os.makedirs(img_dir, exist_ok=True)

doc = fitz.open(pdf_path)
pad = max(2, len(str(len(doc))))
md_lines = []

for i, page in enumerate(doc, start=1):
    pix = page.get_pixmap(dpi=150, alpha=False)
    filename = f"{prefix}_page_{i:0{pad}d}.png"
    pix.save(os.path.join(img_dir, filename))
    md_lines.append(f"![{folder} Page {i}]({raw_base}/{filename})")

with open(md_path, "w", encoding="utf-8") as f:
    f.write("\n\n".join(md_lines) + "\n")

print(f"Done! Saved {len(doc)} pages into {img_dir} and {md_path}")
