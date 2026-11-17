"""Generate editable draw.io diagrams and SVG previews.

Run from repository root: python3 architecture/diagrams/render_drawio.py
Requires the installed draw.io desktop CLI for SVG export. The .drawio sources
are plain XML and remain editable without running this script.
"""

from html import escape
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
DRAWIO = Path('/Applications/draw.io.app/Contents/MacOS/draw.io')

STYLES = {
    'actor': 'rounded=1;whiteSpace=wrap;html=1;arcSize=12;fillColor=#EAF2FF;strokeColor=#365B85;strokeWidth=2;fontColor=#17324D;fontSize=15;align=center;verticalAlign=middle;',
    'core': 'rounded=1;whiteSpace=wrap;html=1;arcSize=12;fillColor=#D9E8FF;strokeColor=#365B85;strokeWidth=2;fontColor=#17324D;fontSize=15;align=center;verticalAlign=middle;',
    'store': 'rounded=1;whiteSpace=wrap;html=1;arcSize=12;fillColor=#E7F5E9;strokeColor=#43815A;strokeWidth=2;fontColor=#17324D;fontSize=15;align=center;verticalAlign=middle;',
    'external': 'rounded=1;whiteSpace=wrap;html=1;arcSize=12;fillColor=#FFF2DC;strokeColor=#9A7644;strokeWidth=2;fontColor=#17324D;fontSize=15;align=center;verticalAlign=middle;',
    'group': 'rounded=1;whiteSpace=wrap;html=1;arcSize=12;fillColor=#F8FBFF;strokeColor=#8AA9CB;strokeWidth=2;fontColor=#17324D;fontSize=16;align=left;verticalAlign=top;spacingLeft=14;spacingTop=12;',
    'note': 'rounded=0;whiteSpace=wrap;html=1;fillColor=none;strokeColor=none;fontColor=#445D75;fontSize=13;align=left;verticalAlign=middle;',
}


class Diagram:
    def __init__(self, name, width, height):
        self.name = name
        self.mxfile = ET.Element('mxfile', host='app.diagrams.net', modified='2026-11-17T00:00:00.000Z', agent='arch-course', version='32.4.1', type='device')
        self.page = ET.SubElement(self.mxfile, 'diagram', id=name, name=name)
        self.model = ET.SubElement(self.page, 'mxGraphModel', dx='1200', dy='800', grid='1', gridSize='10', guides='1', tooltips='1', connect='1', arrows='1', fold='1', page='1', pageScale='1', pageWidth=str(width), pageHeight=str(height), math='0', shadow='0')
        self.root = ET.SubElement(self.model, 'root')
        ET.SubElement(self.root, 'mxCell', id='0')
        ET.SubElement(self.root, 'mxCell', id='1', parent='0')
        self.ids = set()

    def node(self, id_, title, detail, x, y, w, h, kind='actor'):
        assert id_ not in self.ids, id_
        self.ids.add(id_)
        value = f'<b>{escape(title)}</b>' + (f'<br><font style="font-size:11px">{escape(detail)}</font>' if detail else '')
        cell = ET.SubElement(self.root, 'mxCell', id=id_, value=value, style=STYLES[kind], vertex='1', parent='1')
        ET.SubElement(cell, 'mxGeometry', x=str(x), y=str(y), width=str(w), height=str(h), **{'as':'geometry'})

    def note(self, id_, text, x, y, w, h=35):
        self.node(id_, text, '', x, y, w, h, 'note')

    def edge(self, id_, source, target, label='', dashed=False, points=None, ports=''):
        assert source in self.ids and target in self.ids
        style = 'edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#526B86;strokeWidth=2;endArrow=block;endFill=1;fontColor=#445D75;fontSize=12;labelBackgroundColor=#FFFFFF;'
        if dashed: style += 'dashed=1;dashPattern=6 4;'
        style += ports
        cell = ET.SubElement(self.root, 'mxCell', id=id_, value=escape(label), style=style, edge='1', parent='1', source=source, target=target)
        geom = ET.SubElement(cell, 'mxGeometry', relative='1', **{'as':'geometry'})
        if points:
            arr = ET.SubElement(geom, 'Array', **{'as':'points'})
            for x,y in points: ET.SubElement(arr, 'mxPoint', x=str(x), y=str(y))

    def save(self):
        path = ROOT / f'{self.name}.drawio'
        ET.indent(self.mxfile, space='  ')
        ET.ElementTree(self.mxfile).write(path, encoding='utf-8', xml_declaration=True)
        return path


diagrams = []

d = Diagram('context', 1050, 450)
d.node('player','Игрок','браузер',40,80,210,70)
d.node('observer','Зритель / организатор','браузер',40,240,210,70)
d.node('system','World of Webcraft','матчи, покупки, контент',380,140,280,120,'core')
d.node('payment','Платёжный провайдер','внешняя система',780,80,220,70,'external')
d.node('cdn','CDN / объектное хранилище','ресурсы и пакеты',780,250,220,70,'external')
d.edge('c1','player','system','играет'); d.edge('c2','observer','system','наблюдает / управляет')
d.edge('c3','system','payment','платёж'); d.edge('c4','system','cdn','ресурсы')
diagrams.append(d)

d = Diagram('scenarios', 1200, 620)
d.node('s1','UC-02 / UC-03','подбор → матч',50,130,250,80,'core')
d.node('s2','UC-05','покупка → право',50,245,250,80,'core')
d.node('s3','UC-08','пакет → публикация',50,405,250,80,'core')
d.node('v1','Логическое представление','контексты и данные',430,70,300,75)
d.node('v2','Процессное представление','подбор, tick, результат',430,180,300,75)
d.node('v3','Представление разработки','модули и контракты',430,290,300,75)
d.node('v4','Физическое представление','регионы и узлы',430,400,300,75)
d.node('n1','UC-04 / 06 / 07 / 09 / 10','проверяют решение',850,210,290,100,'external')
d.edge('s11','s1','v1'); d.edge('s12','s1','v2'); d.edge('s13','s2','v3'); d.edge('s14','s3','v4')
d.edge('s15','v2','n1','расширение')
diagrams.append(d)

d = Diagram('logical', 1250, 630)
for id_,title,detail,x,y,kind in [
    ('identity','Identity & Player','аккаунт, персонаж, рейтинг',50,100,'actor'),
    ('match','Match orchestration','ticket, reservation, participation',350,100,'actor'),
    ('runtime','Game runtime','команда, мир, результат',650,100,'core'),
    ('result','Result ledger','итог и outbox',950,100,'store'),
    ('commerce','Commerce','заказ, платёж, право',50,330,'actor'),
    ('tournament','Tournament','приглашение, сетка',350,330,'actor'),
    ('catalog','Content catalog','опубликованная версия',650,330,'store'),
    ('content','Content publishing','черновик, версия, решение',950,330,'actor')]:
    d.node(id_,title,detail,x,y,250,80,kind)
d.edge('l1','identity','match'); d.edge('l2','match','runtime')
d.edge('l3','tournament','match'); d.edge('l4','commerce','identity','',True)
d.edge('l5','content','catalog','',True); d.edge('l6','catalog','runtime')
d.edge('l7','runtime','result','',True)
diagrams.append(d)

d = Diagram('process', 1250, 680)
for id_,title,detail,x,y,kind in [
    ('browser','Браузер','заявка + команды',40,85,'actor'),
    ('mm','Matchmaker','подбор игроков',330,85,'actor'),
    ('alloc','Allocator','lease слота',620,85,'actor'),
    ('game','Game runtime','авторитетный мир',910,85,'core'),
    ('input','Команда игрока','move / fire / interact',40,300,'actor'),
    ('validate','Проверка','роль, темп, правила',330,300,'core'),
    ('tick','Симуляция','tick + область видимости',620,300,'core'),
    ('delta','Snapshot / delta','участникам и gateway',910,300,'actor'),
    ('store','Result store + outbox','один durable commit',620,510,'store'),
    ('rating','Player / рейтинг','идемпотентно',910,510,'store')]:
    d.node(id_,title,detail,x,y,235,75,kind)
for id_,src,dst,label in [('p1','browser','mm','1. ticket'),('p2','mm','alloc','2. группа'),('p3','alloc','game','3. lease'),('p4','input','validate','4. команда'),('p5','validate','tick','5. допуск'),('p6','tick','delta','6. дельта'),('p7','tick','store','7. итог'),('p8','store','rating','8. событие')]: d.edge(id_,src,dst,label)
diagrams.append(d)

d = Diagram('development', 1250, 630)
d.node('web','Web client','рендер + prediction + transport',50,90,240,80,'actor')
d.node('api','Модульное приложение','единый deployable для control plane',330,50,500,310,'group')
d.node('api1','Identity / Player','внутренний модуль',380,225,190,75)
d.node('api2','Commerce / Tournament','внутренние модули',600,225,190,75)
d.node('mm','Matchmaker + allocator','отдельный deployable',900,90,250,80,'core')
d.node('runtime','Game runtime','отдельный deployable',900,300,250,80,'core')
d.node('spectator','Spectator gateway','отдельный deployable',900,430,250,80,'actor')
d.node('pipeline','Content pipeline','отдельный deployable',50,430,250,80,'actor')
d.node('contracts','Общие контракты','версии сообщений и пакетов',370,430,190,80,'store')
d.edge('d1','web','api'); d.edge('d2','api','mm'); d.edge('d3','mm','runtime')
d.edge('d4','runtime','spectator','projection'); d.edge('d5','pipeline','contracts','package')
diagrams.append(d)

d = Diagram('physical', 1250, 660)
d.node('client','Браузеры игроков','интернет',50,70,230,75)
d.node('edge','CDN + API edge','версионированный клиент',370,70,230,75)
d.node('route','Региональная маршрутизация','RTT + свободная ёмкость',760,70,320,75)
d.edge('f1','client','edge'); d.edge('f2','edge','route')
d.node('ra','Регион A','зоны доступности 1 и 2',50,240,520,300,'group')
d.node('rb','Регион B','зоны доступности 1 и 2',650,240,520,300,'group')
for pref,x in [('a',80),('b',680)]:
    d.node(pref+'control','Control plane','API + подбор',x,305,200,75)
    d.node(pref+'game','Game pool','независимые матчи',x+245,305,200,75,'core')
    d.node(pref+'db','Regional result / bus','outbox и события',x,425,200,75,'store')
    d.node(pref+'spect','Spectator pool','отдельный fan-out',x+245,425,200,75)
d.edge('f3','route','ra','регион A',ports='exitX=0.25;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;')
d.edge('f4','route','rb','регион B',ports='exitX=0.75;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;')
diagrams.append(d)

for diagram in diagrams:
    source = diagram.save()
    if DRAWIO.exists():
        for format_ in ('svg', 'png'):
            output = source.with_suffix('.' + format_)
            subprocess.run([str(DRAWIO), '--export', '--format', format_, '--theme', 'light', '--scale', '2', '--output', str(output), str(source)], check=True, stdout=subprocess.DEVNULL)
    print(source.name)
