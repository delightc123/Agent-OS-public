"""Export a supplied RGBA logo without redrawing or recoloring its artwork.

Requires Pillow. SVG is an embedded raster wrapper, explicitly not editable paths.
Example: python export_logo.py --source logo.png --out kit --name Brand
"""
from pathlib import Path
import argparse
import base64
import hashlib
import json
from xml.sax.saxutils import escape
from PIL import Image


def export(source, out, name, vector_source=None):
    source, out = Path(source).resolve(), Path(out).resolve()
    im = Image.open(source).convert('RGBA')
    if im.getchannel('A').getextrema()[0] == 255:
        raise ValueError('Source is fully opaque; obtain a transparent master first.')
    original_size = im.size
    side = max(im.size)
    offset = ((side - im.width) // 2, (side - im.height) // 2)
    if im.width != im.height:
        square = Image.new('RGBA', (side, side), (0, 0, 0, 0))
        square.alpha_composite(im, offset)
        im = square
    out.mkdir(parents=True, exist_ok=True)
    for folder in ('png', 'webp', 'favicon', 'svg'):
        (out / folder).mkdir(exist_ok=True)
    sizes = (16, 24, 32, 48, 64, 128, 180, 192, 256, 512, 1024)
    for size in sizes:
        image = im.resize((size, size), Image.Resampling.LANCZOS)
        image.save(out / 'png' / f'logo-{size}.png')
        image.save(out / 'webp' / f'logo-{size}.webp', lossless=True)
    for size in (16, 32, 48, 180, 192, 512):
        image = im.resize((size, size), Image.Resampling.LANCZOS)
        image.save(out / 'favicon' / f'icon-{size}.png')
    ico_source = im if min(im.size) >= 48 else im.resize((48, 48), Image.Resampling.LANCZOS)
    ico_source.save(out / 'favicon' / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
    encoded = base64.b64encode(source.read_bytes()).decode('ascii')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {im.width} {im.height}" '
           f'role="img" aria-label="{escape(name)} logo"><title>{escape(name)} logo</title>'
           '<desc>Embedded PNG artwork. Raster-backed SVG, not editable vector paths.</desc>'
           f'<image x="{offset[0]}" y="{offset[1]}" width="{original_size[0]}" height="{original_size[1]}" href="data:image/png;base64,{encoded}"/></svg>')
    (out / 'svg' / 'logo-raster-backed.svg').write_text(svg)
    if vector_source:
        import xml.etree.ElementTree as ET
        import shutil
        tree = ET.parse(vector_source)
        if any(node.tag.split('}')[-1] == 'image' for node in tree.iter()):
            raise ValueError('Vector companion contains embedded images; do not label it editable vector artwork.')
        shutil.copy2(vector_source, out / 'svg' / 'logo.svg')
    (out / 'favicon' / 'site.webmanifest').write_text(json.dumps({
        'name': name, 'short_name': name,
        'icons': [{'src': f'icon-{s}.png', 'sizes': f'{s}x{s}', 'type': 'image/png'} for s in (192, 512)],
        'display': 'standalone'
    }, indent=2))
    result = {
        'name': name, 'source': str(source.relative_to(out.parent)) if source.is_relative_to(out.parent) else source.name,
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'source_size': list(original_size), 'export_canvas': list(im.size), 'export_sizes': list(sizes),
        'svg_type': 'Editable SVG companion plus a raster-backed wrapper' if vector_source else 'Embedded raster; no editable vector reconstruction',
        'processing': 'Transparent square padding if needed, resampling and encoding; master unchanged',
        'small_size_note': 'Rendered 3D detail can be lost at 16px; inspect native-size previews before integration.',
        'files': []
    }
    for p in sorted(out.rglob('*')):
        if not p.is_file() or p.name == 'manifest.json':
            continue
        result['files'].append({'path': str(p.relative_to(out)), 'bytes': p.stat().st_size})
        if p.suffix in ('.png', '.webp', '.ico'):
            with Image.open(p) as check:
                check.load()
    (out / 'manifest.json').write_text(json.dumps(result, indent=2))
    print(f'{name}: {len(result["files"])} exports verified in {out}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', required=True)
    parser.add_argument('--out', required=True)
    parser.add_argument('--name', required=True)
    parser.add_argument('--vector-source', help='Optional genuine editable SVG companion, containing no embedded images')
    args = parser.parse_args()
    export(args.source, args.out, args.name, args.vector_source)
