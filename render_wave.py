"""Render a seamless H.264 loop of illuminated waves in perspective."""
from pathlib import Path
import subprocess
import cv2
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent
width, height = 1200, 400
y, x = np.mgrid[:height, :width]
glow = np.exp(-((x-790)/450)**2 - ((y-165)/115)**2)
background = np.uint8(np.stack([8+20*glow, 11+18*glow, 27+48*glow], axis=2))
overlay = Image.new('RGBA', (width, height))
draw = ImageDraw.Draw(overlay)
for label, size, top, font, color in [
    ('Mohammed Aaiz', 70, 45, 'segoeuib.ttf', '#f1f4ff'),
    ('AI and Machine Learning', 30, 132, 'segoeui.ttf', '#9cecff'),
]:
    draw.text((64, top), label, font=ImageFont.truetype(font, size), fill=color)
overlay = np.asarray(overlay)
mask = overlay[:,:,3] > 0
alpha = overlay[mask,3:4].astype(float)/255
X,Z = np.meshgrid(np.linspace(-23,23,175),np.linspace(23,2.8,68))
scale = 540/Z
screen_x = 600 + X*scale
video = root/'assets'/'profile-wave.mp4'
encoder = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), '-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1200x400','-r','24','-i','-', '-an','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(video)], stdin=subprocess.PIPE)
for frame in range(144):
    phase = 2*np.pi*frame/144
    wave = .56*np.sin(.66*X+.8*Z-phase) + .36*np.cos(.35*X-.63*Z+phase)
    screen_y = 168 + (2.65-wave)*scale
    points = np.int32(np.stack([screen_x,screen_y],axis=-1))
    canvas = background.copy()
    for row in range(len(points)-1):
        crest = (np.mean(wave[row])+1)/2
        hue = .5+.5*np.sin(Z[row,0]*.65-phase)
        fog = .35+.65*row/(len(points)-1)
        color = tuple(int(c*fog) for c in (70+115*hue,205-91*hue,245))
        cv2.fillPoly(canvas,[np.concatenate([points[row],points[row+1,::-1]])],(19,24,51))
        cv2.polylines(canvas,[points[row]],False,color,1,cv2.LINE_AA)
    canvas[mask] = overlay[mask,:3]*alpha + canvas[mask]*(1-alpha)
    encoder.stdin.write(canvas.tobytes())
encoder.stdin.close()
if encoder.wait():
    raise RuntimeError('Video encoding failed')
