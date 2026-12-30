import base64,re,pathlib
D=pathlib.Path(__file__).resolve().parent; R=D.parent
s=(R/'ders2/src/head.html').read_text(encoding='utf-8').replace('2. Hafta · Yapay Zekâyla Sunum Kurmak','3. Hafta · Yapamam Dediğiniz Beş İş')+(D/'src/body.html').read_text(encoding='utf-8')
s=s.replace('{{PHOTO}}','data:image/jpeg;base64,'+base64.b64encode((R/'assets/hev.jpg').read_bytes()).decode())
s=re.sub(r'\{\{IMG_(\w+)\}\}',lambda m:'data:image/jpeg;base64,'+base64.b64encode((R/f'assets/odev/{m.group(1)}.jpg').read_bytes()).decode(),s)
MT={'txt':'text/plain;charset=utf-8','xlsx':'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'}
s=re.sub(r'\{\{F_([\w.]+)\}\}',lambda m:'data:'+MT[m.group(1).split('.')[-1]]+';base64,'+base64.b64encode((D/'belgeler'/m.group(1)).read_bytes()).decode(),s)
def logo(m):
    v=(R/f'assets/logos/{m.group(1)}.svg').read_text(encoding='utf-8')
    v=re.sub(r'\s(width|height|style)="[^"]*"','',v,count=3)
    v=re.sub(r'<title>.*?</title>','',v)
    if 'fill=' not in v.split('>')[0]: v=v.replace('<svg','<svg fill="currentColor"',1)
    return v
s=re.sub(r'\{\{L_(\w+)\}\}',logo,s)
fc=(R/'src/fonts.css').read_text(encoding='utf-8')
fc=re.sub(r'url\(assets/fonts/([^)]+)\)',lambda m:'url(data:font/woff2;base64,'+base64.b64encode((R/'assets/fonts'/m.group(1)).read_bytes()).decode()+')',fc)
s=re.sub(r'<link rel="preconnect"[^>]*>\n<link href="https://fonts.googleapis.com[^>]*>','<style>'+fc+'</style>',s)
assert '{{' not in s
(D/'index.html').write_text(s,encoding='utf-8')
print(len(s))
