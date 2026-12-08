"""Draw the workbook cover and nine-stop study map for the repository homepage.
Run: python docs/visual-sources/build_workbook_spread.py . Uses only Python's standard library.
"""
import argparse
from pathlib import Path
from html import escape
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=Path(__file__).resolve().parents[2]/'docs/media');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
ink='#142C37'; mint='#AEE4C0';paper='#FEF8E9';gold='#FFCE45';coral='#EF6C4F';blue='#286893';green='#245A49'
sans="Arial,'Microsoft YaHei',sans-serif";mono="Consolas,'Courier New',monospace"
def tx(x,y,s,fs,c=ink,wt=400,ff=sans,anchor='start',space=0):
 return f'<text x="{x}" y="{y}" font-family="{ff}" font-size="{fs}" fill="{c}" font-weight="{wt}" text-anchor="{anchor}" letter-spacing="{space}">{escape(str(s))}</text>'
def rec(x,y,w,h,c,rx=0,stroke='none',sw=1):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" stroke="{stroke}" stroke-width="{sw}"/>'
def ln(x,y,X,Y,c,sw):return f'<path d="M{x},{y} L{X},{Y}" stroke="{c}" stroke-width="{sw}" fill="none"/>'
def circ(x,y,r,c,stroke='none',sw=1):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{stroke}" stroke-width="{sw}"/>'
def svg(w,h,items,title,desc):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img"><title>{escape(title)}</title><desc>{escape(desc)}</desc>'+''.join(items)+'</svg>'
def cards(x,y,k=1):
 # Two overlapping work cards reproduce the unique keys in the exercise, not invented production rows.
 q=['<g transform="translate('+str(x)+' '+str(y)+') scale('+str(k)+')">']
 for xx,yy,w,h,rot,color,head,nums in [(7,8,178,210,-11,gold,'ORDERS',[101,102,103]),(169,30,178,210,8,paper,'USERS',[101,102,104])]:
  q += [f'<g transform="translate({xx} {yy}) rotate({rot} 85 100)">',rec(5,7,w,h,ink,6),rec(0,0,w,h,color,6,ink,2.5)]
  for px in (22,46,70):q+=[circ(px,15,4,ink)]
  q += [tx(14,50,head,24,ink,800,mono),ln(12,62,w-12,62,ink,2)]
  for i,n in enumerate(nums):q += [tx(16,89+42*i,f'0{i+1}',12,green,700,mono),tx(65,92+42*i,n,27,ink,800,mono),ln(12,105+42*i,w-12,105+42*i,ink,.7)]
  q+=['</g>']
 q += ['</g>'];return q
def hero(m):
 w,h=(440,460) if m else (1080,395);q=[rec(0,0,w,h,mint)]; right=w-22
 for xx in range(8,w,16):
  for yy in range(8,h-42,16):
   if (m and yy>198) or (not m and xx<475):q+=[circ(xx,yy,.8,'#77AE92')]
 if m:
  q += [rec(19,17,166,27,ink,13),tx(102,36,'FIELD WORKBOOK',13,paper,700,mono,'middle',1.1),tx(20,94,'DATA / LAB',51,ink,900),tx(21,133,'数据分析练习册',30,ink,800),tx(21,165,'从三笔订单出发，学会查表、合表和解释。',16,green,600)]
  q+=cards(54,197,.92)
  q += [rec(0,h-40,w,40,ink),tx(20,h-15,'09 周路线',16,paper,700),tx(w-22,h-15,'01 / 09  →',16,gold,800,mono,'end')]
 else:
  q+=cards(64,73,1.08)
  q += [rec(486,33,225,32,ink,16),tx(599,55,'FIELD WORKBOOK  /  01',14,paper,700,mono,'middle',1.1),tx(483,156,'DATA / LAB',80,ink,900),tx(489,218,'数据分析练习册',43,ink,800),tx(491,260,'从三笔订单出发，学会查表、合表和解释。',23,green,600)]
  q += [rec(0,340,w,55,ink),tx(32,375,'上手练习',20,paper,700),tx(176,375,'01  连接',20,gold,700),tx(320,375,'02  验证',20,paper,700),tx(459,375,'03  解释',20,paper,700),tx(w-33,375,'09 WEEKS  /  自主学习路线',17,mint,700,mono,'end')]
 return svg(w,h,q,'DATA / LAB 数据分析练习册','两张练习卡显示订单表的用户键 101、102、103 和用户资料表的用户键 101、102、104；来自第一周连接脚本。')
for m in (False,True):(a.out/('workbook-native-mobile.svg' if m else 'workbook-native.svg')).write_text(hero(m),encoding='utf-8')
def path():
 q=[rec(0,0,780,335,paper),tx(30,44,'学习路线',30,ink,800),tx(750,42,'9 STOPS · 路线示意，不是完成进度',14,green,600,mono,'end'),ln(30,60,750,60,ink,1)]
 nodes=[(75,108,'Pandas'),(229,108,'SQL'),(382,108,'指标'),(535,108,'A/B'),(690,108,'统计'),(690,228,'报告'),(535,228,'归因'),(382,228,'讲解'),(229,228,'复盘')]
 q+=['<path d="M75 108 H690 C762 108 762 228 690 228 H229" fill="none" stroke="#263C47" stroke-width="6" stroke-linecap="round"/>']
 for i,(xx,yy,lab) in enumerate(nodes):
  c=gold if i<3 else mint if i<7 else coral
  q+=[circ(xx,yy,20,c,ink,2.5),tx(xx,yy+6,str(i+1).zfill(2),16,ink,800,mono,'middle'),tx(xx,yy+47,lab,20,ink,700,anchor='middle')]
 q += [ln(30,290,750,290,ink,1),tx(32,317,'01—03  处理数据',16,green,700),tx(302,317,'04—07  做出判断',16,green,700),tx(574,317,'08—09  讲清结果',16,green,700)]
 return svg(780,335,q,'九周学习路线','01 Pandas，02 SQL，03 指标，04 A/B，05 统计，06 报告，07 归因，08 讲解，09 复盘。')
(a.out/'nine-stop-route.svg').write_text(path(),encoding='utf-8')
