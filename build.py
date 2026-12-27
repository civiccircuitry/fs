"""Builds franksindaco.com: python3 build.py writes the finished page into docs, which GitHub Pages serves.
The words are in page.html, the look is in site/style.css, and the map is drawn from data/map.json."""
import json, re, shutil, pathlib
H = pathlib.Path(__file__).parent; M = json.load(open(H / "data/map.json"))
towns = {"Wilkes-Barre": (20, 8), "Scranton": (17, 8), "Pittston": (17, 9), "Nanticoke": (17, 13), "Tunkhannock": (17, 8)}
t = ""
for n, (dx, dy) in towns.items():
    x, y = M["towns"][n]; home = n == "Wilkes-Barre"; far = n in ("Nanticoke", "Tunkhannock")
    t += f'<g{" class=far" if far else ""}><circle class="dot{" home" if home else ""}" cx="{x}" cy="{y}" r="{11 if home else 6}"/><text class="tn{" home" if home else ""}" x="{x + dx}" y="{y + dy}">{n}</text></g>'
svg = f'''<svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" role="img" aria-label="A contour map of the Wyoming Valley. The Lackawanna River joins the Susquehanna at Pittston, above Wilkes-Barre.">
<path class="floor" fill-rule="evenodd" d="{M['floor']}"/><path class="high" fill-rule="evenodd" d="{M['high']}"/>
<path class="c" d="{M['light']}"/><path class="c2" d="{M['heavy']}"/>
<path class="r r2" d="{M['lac']}"/><path class="r r1" d="{M['sus']}"/>
<path id="sn" fill="none" d="{M['sname']}"/><path id="ln" fill="none" d="{M['lname']}"/>
<text class="rn"><textPath href="#sn" startOffset="50%" text-anchor="middle">Susquehanna River</textPath></text>
<text class="rn"><textPath href="#ln" startOffset="50%" text-anchor="middle">Lackawanna River</textPath></text>
{t}</svg>'''
p = (H / "page.html").read_text()
p = p.replace("%%map%%", svg)
text = re.sub(r"<[^>]+>", " ", re.sub(r"<(svg|style|script).*?</\1>", " ", p, flags=re.S))
bad = [c for c in p if ord(c) > 126 or (ord(c) < 32 and c not in "\n")]; assert not bad, bad[:5]
assert not re.search(r"\s-\s|--", re.sub(r"<!--.*?-->", "", text)), "a dash in the text"
out = H / "docs"; shutil.rmtree(out, ignore_errors=True); shutil.copytree(H / "site", out); (out / "index.html").write_text(p)
(out / "CNAME").write_text("franksindaco.com\n"); (out / ".nojekyll").write_text("")
print(out, sum(f.stat().st_size for f in out.rglob("*") if f.is_file()), "bytes;", len(text.split()), "words")
