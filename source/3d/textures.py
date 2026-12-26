"""Ruled notebook paper for the renders. Usage: python 3d/textures.py <render dir>"""
import sys
from PIL import Image, ImageDraw
def ruled(w,h,rows,name,margin=True):
    i=Image.new('RGB',(w,h),'#FFFFFF'); d=ImageDraw.Draw(i)
    for k in range(1,rows): d.line([(0,h*k/rows),(w,h*k/rows)],fill='#9CC3E2',width=max(3,w//420))
    if margin: d.line([(w*.045,0),(w*.045,h)],fill='#F0A3A0',width=max(3,w//420))
    i.save(f'{sys.argv[1]}/{name}.png')
ruled(2400,1762,8,'tex_page'); ruled(1000,1337,12,'tex_small',False)
