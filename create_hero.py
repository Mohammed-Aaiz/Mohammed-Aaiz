from PIL import Image, ImageDraw, ImageFont
import math

W, H = 1000, 320
FONT = 'C:/Windows/Fonts/segoeuib.ttf'
REG = 'C:/Windows/Fonts/segoeui.ttf'
frames = []
for n in range(48):
    t = n / 48
    im = Image.new('RGB', (W, H), '#0d1117')
    d = ImageDraw.Draw(im)
    # A moving perspective floor gives depth without a central 3D object.
    horizon = 173
    for x in range(-1200, 2201, 130):
        d.line((500 + (x - 500) * .03, horizon, x, H), fill='#252447', width=1)
    for i in range(1, 13):
        z = ((i + t) / 13) ** 2
        y = horizon + int((H - horizon) * z)
        d.line((0, y, W, y), fill=(int(35 + z * 25), int(34 + z * 31), int(66 + z * 43)), width=1)
    # Glowing particles travel smoothly around the horizon.
    for i in range(35):
        x = (i * 173 + 47) % W
        y = 18 + (i * 67) % 146
        a = .5 + .5 * math.sin(2 * math.pi * t + i * 1.7)
        c = (int(50 + 75*a), int(78 + 115*a), int(120 + 125*a))
        r = 1 if i % 4 else 2
        d.ellipse((x-r,y-r,x+r,y+r), fill=c)
    d.rounded_rectangle((22, 20, W-22, H-20), radius=16, outline='#302c50', width=2)
    d.text((500, 63), 'MOHAMMED AAIZ', font=ImageFont.truetype(FONT, 54), anchor='mm', fill='#f3f2ff', stroke_width=0)
    d.text((500, 111), 'AI  /  MACHINE LEARNING  /  COMPUTER VISION', font=ImageFont.truetype(REG, 17), anchor='mm', fill='#9ee7f6')
    d.text((500, 141), 'BUILDING INTELLIGENT IDEAS INTO REAL APPLICATIONS', font=ImageFont.truetype(REG, 13), anchor='mm', fill='#b4a6d7')
    frames.append(im)
frames[0].save('assets/hero-depth.gif', save_all=True, append_images=frames[1:], duration=70, loop=0, optimize=True)
frames[0].save('assets/hero-depth.png', optimize=True)
