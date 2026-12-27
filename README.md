# franksindaco.com

One page, built from the files here.

1. `page.html` holds the words.
2. `site/` holds the style sheet, the fonts (SIL Open Font License), the book's cover, the picture shown when the page is shared, the icon and the missing page.
3. `data/map.json` holds the lines of the map: contours every 30 meters from the U.S. Geological Survey's 3D Elevation Program, and two rivers from its National Hydrography Dataset.
4. `python3 build.py` writes the finished site into `docs/`, which is what GitHub Pages serves.
