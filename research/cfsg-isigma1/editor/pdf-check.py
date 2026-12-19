"""Optional independent reading of PDF output and its internal links."""
from pathlib import Path
from hashlib import sha256
from importlib.metadata import version
import sys
import pypdf
import pypdfium2
import PIL.ImageChops
import PIL.Image

def require(ok, error):
    if not ok:
        raise ValueError(error)

def check(path):
    print("Packages", *(x+"="+version(x) for x in ("pypdf","pypdfium2","Pillow")))
    print("PDF", path.name, sha256(path.read_bytes()).hexdigest())
    r = pypdf.PdfReader(path, strict=True)
    destinations = r.named_destinations
    internal = 0
    urls = set()
    boxes = []
    with pypdfium2.PdfDocument(path) as render:
        require(len(render) == len(r.pages) > 0, "page count")
        for number, page in enumerate(r.pages):
            for item in page.get("/Annots", []):
                action = item.get_object()["/A"]
                if action["/S"] == "/GoTo":
                    dest = str(action["/D"])
                    require(dest in destinations, dest)
                    i = r.get_destination_page_number(destinations[dest])
                    require(i is not None and 0 <= i < len(render), (number, dest, i))
                    internal += 1
                elif action["/S"] == "/URI":
                    uri = str(action["/URI"])
                    require(uri.startswith("https://"), uri)
                    urls.add(uri)
                else:
                    raise ValueError(action)
            view = render[number]
            words = view.get_textpage()
            body = words.get_text_bounded()
            require("??" not in body and len(body.strip()) > 30, ("text", number + 1))
            grey = view.render(scale=1, grayscale=True).to_pil().convert("L")
            x0, y0, x1, y1 = PIL.ImageChops.invert(grey).getbbox()
            box = (x0, y0, grey.width-x1, grey.height-y1)
            require(min(box) >= 12, ("edge", number + 1, box))
            boxes.append(box)
            words.close()
            view.close()
    print(len(boxes), "pages rendered, minimum outer margins at 72 dpi (left, top, right, bottom)",
          tuple(map(min, zip(*boxes))))
    print(len(destinations), "named destinations,", internal, "internal links resolved,",
          len(urls), "distinct HTTPS destinations")
    print("The PDF test does not fetch remote pages or check the mathematical proof.")

if __name__ == "__main__":
    check(Path(sys.argv[1]))
