import base64,re,pathlib
R=pathlib.Path(__file__).resolve().parent.parent
s=(R/'src/ders1.src.html').read_text(encoding='utf-8')
s=s.replace('{{PHOTO}}','data:image/jpeg;base64,'+base64.b64encode((R/'assets/hev.jpg').read_bytes()).decode())
def logo(m):
    v=(R/f'assets/logos/{m.group(1)}.svg').read_text(encoding='utf-8')
    v=re.sub(r'\s(width|height|style)="[^"]*"','',v,count=3)
    v=re.sub(r'<title>.*?</title>','',v)
    if 'fill=' not in v.split('>')[0]: v=v.replace('<svg','<svg fill="currentColor"',1)
    return v
s=re.sub(r'\{\{L_(\w+)\}\}',logo,s)
(R/'index.html').write_text(s,encoding='utf-8')
print(len(s))
