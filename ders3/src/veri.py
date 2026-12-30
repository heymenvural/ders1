import random,datetime as D,pathlib
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
random.seed(27)
B=pathlib.Path(__file__).resolve().parent.parent/'belgeler'
birim=['İdari İşler','Muhasebe','Eğitim','Bilgi İşlem','Müdürlük']
K={'Kırtasiye':(['Ege Kırtasiye','Kalem Ofis'],['Fotokopi kâğıdı','Klasör ve dosya','Kalem ve not defteri'],(180,1600),120),
'Toner ve yazıcı':(['Baskı Merkezi','Net Yazıcı'],['Toner','Yazıcı bakımı'],(650,2900),62),
'Kurye ve kargo':(['Hızlı Kurye','Ova Kargo'],['Acele evrak teslimi','Kargo gönderisi'],(140,520),110),
'İkram':(['Çınar Pastanesi','Merkez Market'],['Toplantı ikramı','Çay ve kahve'],(220,1500),84),
'Temizlik':(['Parlak Temizlik'],['Temizlik malzemesi'],(400,1900),52),
'Bakım onarım':(['Usta Teknik'],['Klima bakımı','Elektrik onarımı','Mobilya onarımı'],(700,4200),36),
'Ulaşım':(['Vadi Turizm'],['Personel ulaşımı','Araç yakıtı'],(300,1800),33)}
rows=[]
def day(m0=1,m1=12):
    while 1:
        d=D.date(2026,random.randint(m0,m1),random.randint(1,28))
        if d.weekday()<5:return d
n=1000
for k,(t,a,(lo,hi),c) in K.items():
    for i in range(c):
        d=day(10,12) if (k=='Kurye ve kargo' and i<62) else day()
        b='Muhasebe' if (k=='Kurye ve kargo' and i<48) else random.choice(birim)
        n+=1
        rows.append([d,f'F2026-{n}',b,k,random.choice(t),random.choice(a),random.randint(lo//10,hi//10)*10])
big=sorted([r for r in rows if r[3] in('Bakım onarım','Toner ve yazıcı') and r[0].month<11],key=lambda r:-r[6])
for r in (big[2],big[9],big[21]):
    d=r[0]+D.timedelta(days=random.randint(9,20))
    while d.weekday()>4:d+=D.timedelta(days=1)
    rows.append([d]+r[1:])
rows.sort(key=lambda r:r[0])
assert len(rows)==500,len(rows)
wb=Workbook();ws=wb.active;ws.title='Giderler 2026'
ws.append(['Tarih','Fatura No','Birim','Kategori','Tedarikçi','Açıklama','Tutar (TL)'])
for r in rows:ws.append(r)
for c in ws[1]:c.font=Font(name='Arial',bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='1F2A37')
for row in ws.iter_rows(min_row=2):
    for c in row:c.font=Font(name='Arial',size=10)
    row[0].number_format='DD.MM.YYYY';row[6].number_format='#,##0'
for c,w in zip('ABCDEFG',(12,14,14,18,20,24,12)):ws.column_dimensions[c].width=w
ws.freeze_panes='A2';ws.auto_filter.ref='A1:G501'
n2=wb.create_sheet('Not');n2['A1']='Bu tablo ders için üretilmiş örnek veridir. Gerçek bir kuruma ait değildir.';n2['A1'].font=Font(name='Arial');n2.column_dimensions['A'].width=80
wb.save(B/'giderler_2026.xlsx')
import pandas as pd
f=pd.read_excel(B/'giderler_2026.xlsx');T='Tutar (TL)'
print(f[T].sum());print(f.groupby('Kategori')[T].agg(['sum','count']).sort_values('sum'))
dup=f[f.duplicated('Fatura No',keep=False)].sort_values('Fatura No');print(dup.to_string());print('dup',f[f.duplicated('Fatura No')][T].sum())
k=f[f.Kategori=='Kurye ve kargo'];q=k.groupby(k.Tarih.dt.quarter)[T].agg(['sum','count']);print(q);print(k[k.Tarih.dt.quarter==4].groupby('Birim')[T].agg(['sum','count']))
