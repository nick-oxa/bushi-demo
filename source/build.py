"""Packs index.html and its pictures into the single ../index.html that is online. Run it inside source/: python build.py"""
import base64,re
h=open('index.html',encoding='utf8').read()
uri=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
h=re.sub(r'<link rel="preload"[^>]*>\n','',h)
# pictures used twice are stored once, as CSS variables
for f in sorted(set(re.findall(r'url\((assets/[^)]+)\)',h))):
    v='--img-'+re.sub(r'\W','-',f[7:-5]); h=h.replace(f'url({f})',f'var({v})').replace(':root{',':root{\n  '+v+f':url({uri(f)});',1)
h=re.sub(r'src="(assets/[^"]+)"',lambda m:f'src="{uri(m[1])}"',h)
assert 'assets/' not in h
open('../index.html','w',encoding='utf8',newline='\n').write(h); print('../index.html',len(h)//1024,'KB')
