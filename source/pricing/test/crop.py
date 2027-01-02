import sys, os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
w = sys.argv[1]; seg = int(sys.argv[2]) if len(sys.argv) > 2 else 1700; scale = float(sys.argv[3]) if len(sys.argv) > 3 else 1
im = Image.open(os.path.join(HERE, 'shots', f'full-{w}.png'))
n = 0
for y in range(0, im.height, seg):
    c = im.crop((0, y, im.width, min(y + seg, im.height)))
    if scale != 1: c = c.resize((int(c.width * scale), int(c.height * scale)), Image.LANCZOS)
    c.save(os.path.join(HERE, 'shots', f'seg-{w}-{n}.png')); n += 1
print(n, 'segments', im.size)
