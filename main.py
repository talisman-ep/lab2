from PIL import Image, ImageDraw
from pathlib import Path

folder = Path(__file__).resolve().parent
width, height = 960, 540

image = Image.new('RGB', (width, height), 'white')
draw = ImageDraw.Draw(image)
count = 0

with open(folder / 'DS3.txt', 'r', encoding='utf-8') as file:
    for line in file:
        if not line.strip():
            continue

        x, y = map(int, line.split())

        if 0 <= x < width and 0 <= y < height:
            draw.point((x, height - 1 - y), fill='black')
            count += 1

image.save(folder / 'result.png')

print(f'Points drawn: {count}')
print('Image saved: result.png (960 x 540)')