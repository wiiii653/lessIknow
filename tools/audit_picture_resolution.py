"""Check exported bitmap geometry and render galleries in display proportions.

Usage: python tools/audit_picture_resolution.py EXPORT_DIRECTORY OUTPUT_DIRECTORY
Run dump_bitmap_assets.py first to verify the export against the built XEX.
Masks, atlases and sprites are deliberately not treated as full-screen images.
"""
import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw

# (accepted native sizes, role). All full pictures cover 160 clocks x 192 lines.
CONTRACTS = {
    '01-intro/plasma': ({(80,64)}, 'picture'),
    '01-intro/title-masks': ({(80,32)}, 'mask'),
    '02-school/pan': ({(160,64)}, 'picture'),
    '02-school/story': ({(160,192)}, 'picture'),
    '02-school/portrait': ({(160,64)}, 'picture'),
    '02-school/practice': ({(160,192)}, 'atlas'),
    '03-dance/front': ({(160,64)}, 'picture'),
    '03-dance/side': ({(68,56)}, 'sprite'),
    '03-dance/inbetweens': ({(160,64)}, 'picture'),
    '04-kaleidoscope/frames': ({(160,96),(160,64)}, 'picture'),
    '05-bananas/v0': ({(160,96)}, 'picture'),
    '05-bananas/v1': ({(160,96)}, 'picture'),
    '06-trevor/panels': ({(160,64)}, 'picture'),
    '06-trevor/tunnel': ({(160,64)}, 'picture'),
    '06-trevor/legacy': ({(160,64)}, 'legacy'),
    '07-hero/poses': ({(160,56)}, 'picture'),
    '07-hero/shatter': ({(160,56)}, 'picture'),
    '07-hero/arena': ({(200,64),(160,56)}, 'plate'),
    '08-final/scene': ({(160,64)}, 'picture'),
}


def display_image(image, role):
    """Use the renderer's floor row selection, not square source pixels."""
    width, height = image.size
    if role in ('picture', 'legacy') or (role == 'plate' and width == 160):
        target_width, target_height = 320, 192
    elif role == 'mask':
        target_width, target_height = width*4, height*3
    else:
        target_width, target_height = width*2, height*3
    source = image.convert('RGB')
    result = Image.new('RGB', (target_width,target_height))
    for y in range(target_height):
        row = source.crop((0,y*height//target_height,width,y*height//target_height+1))
        result.paste(row.resize((target_width,1), Image.Resampling.NEAREST), (0,y))
    return result


def audit(root, output):
    manifest = json.loads((root/'manifest.json').read_text())
    output.mkdir(parents=True,exist_ok=True)
    rows, galleries, seen = [], {}, set()
    for group in manifest['groups']:
        for asset in group['assets']:
            name = asset['path']; key = name.rsplit('/',1)[0]
            sizes, role = CONTRACTS[key]; seen.add(key)
            with Image.open(root/name) as image:
                assert image.size == (asset['width'],asset['height']), name
                assert image.size in sizes, (name,image.size)
                assert image.mode == 'P', name
                assert max(image.tobytes()) < 1 << asset['bits_per_pixel'], name
                w,h = image.size
                edges = [label for label,box in (
                    ('top',(0,0,w,1)),('bottom',(0,h-1,w,h)),
                    ('left',(0,0,1,h)),('right',(w-1,0,w,h)))
                    if image.crop(box).getbbox() is None]
                rows.append({'path':name,'native':[w,h],'role':role,
                             'black_edges_for_review':edges})
                frames = [(image.copy(),role)]
                if role == 'atlas':
                    frames = [(image.crop((0,y,160,y+64)),'picture') for y in (0,64,128)]
                for index,(frame,frame_role) in enumerate(frames):
                    label = Path(name).stem + (f' shot {index}' if role=='atlas' else '')
                    galleries.setdefault(key,[]).append((label,display_image(frame,frame_role)))
    assert seen == set(CONTRACTS), set(CONTRACTS)-seen
    for key, frames in galleries.items():
        cell_width = max(im.width for _,im in frames)+12
        cell_height = max(im.height for _,im in frames)+28
        columns = min(4,len(frames))
        sheet = Image.new('RGB',(columns*cell_width,((len(frames)+columns-1)//columns)*cell_height),'#171720')
        draw = ImageDraw.Draw(sheet)
        for i,(label,im) in enumerate(frames):
            x,y = i%columns*cell_width,i//columns*cell_height
            draw.text((x+6,y+4),label,fill='white');sheet.paste(im,(x+6,y+22))
        sheet.save(output/(key.replace('/','-')+'.png'))
    report = {'manifest_sha256':hashlib.sha256((root/'manifest.json').read_bytes()).hexdigest(),
              'source':manifest['source'],'assets_checked':len(rows),
              'geometry_failures':0,'assets':rows}
    (output/'geometry.json').write_text(json.dumps(report,indent=2)+'\n')
    print(f'{len(rows)} asset geometries checked; {len(galleries)} display-proportion galleries')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('export',type=Path)
    parser.add_argument('output',type=Path)
    args = parser.parse_args()
    audit(args.export,args.output)
