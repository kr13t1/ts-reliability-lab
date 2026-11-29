# -*- coding: utf-8 -*-
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
import sys,math
for f,name in [('DejaVuSans','s'),('DejaVuSans-Bold','b'),('DejaVuSerif','ser')]:
 fm.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/'+f+'.ttf'))
W,H=960,540
c=Canvas(sys.argv[1],pagesize=(W,H))
c.setTitle('Алгоритм интервального оценивания интегральных показателей');c.setAuthor('Кристина Прозорова')
ink='#163333'; teal='#006D67'; pale='#DDEDE6'; paper='#FAFAF5'; muted='#526A66'; red='#AC5038'; gold='#E5AA68'
def co(v):return HexColor(v)
def bg(x,y,w,h,col):c.setFillColor(co(col));c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def line(x,y,X,Y,col=muted,width=1):
 c.setStrokeColor(co(col));c.setLineWidth(width);c.line(x,H-y,X,H-Y)
def txt(x,y,s,size=19,font='s',col=ink):
 assert x+fm.stringWidth(s,font,size)<W-8,(s,x+fm.stringWidth(s,font,size))
 c.setFillColor(co(col));c.setFont(font,size);c.drawString(x,H-y,s)
def wrap(x,y,s,w,size=19,font='s',col=ink,lead=None):
 ss=''
 for word in s.split():
  if ss and fm.stringWidth(ss+' '+word,font,size)>w:
   txt(x,y,ss,size,font,col);y+=lead or size*1.43;ss=word
  else:ss=(ss+' '+word).strip()
 if ss:txt(x,y,ss,size,font,col)
 return y
def header(cat,title):
 global pg
 pg+=1;bg(0,0,W,H,paper);txt(44,33,cat,13,'b',teal);txt(44,90,title,32,'ser');line(44,110,916,110,'#BCCAC1')
def end(note='Кристина Прозорова   /   Прикладная математика   /   НИТУ МИСИС'):
 line(44,501,916,501,'#BCCAC1');txt(44,523,note,11,'s',muted);txt(885,523,str(pg).zfill(2),12,'b',teal);c.showPage()
def block(y,label,s):
 txt(45,y,label,17,'b',teal);wrap(305,y,s,600,19)
def panel(y,s,sz=21):
 bg(44,y,872,62,pale);wrap(61,y+37,s,842,sz,'ser')
def link(x,y,label,url,size=13):
 txt(x,y,label,size,'s',teal);c.linkURL(url,(x,H-y-3,x+fm.stringWidth(label,'s',size),H-y+size),relative=0)
def dot(x,y,r=4,color=teal):
 c.setFillColor(co(color));c.circle(x,H-y,r,fill=1,stroke=0)
pg=0
header('СТАТЬЯ  /  ПОДТВЕРЖДЁННЫЙ РЕЗУЛЬТАТ','Что показал эксперимент с акселерометром')
wrap(44,154,'WISDM · участник 1601 · ось X · 4512 отсчётов',870,21,'b')
wrap(44,202,'32 искусственных замирания с известной маской. Исходный участок сохранён для проверки Hold, Linear и AR(10).',825,20)
line(477,274,477,405,'#BCCAC1')
txt(48,327,'8 из 8',46,'ser',teal);wrap(48,364,'окон: у AR(10) ниже RMSE значений, чем у Linear.',385,18)
txt(514,327,'4 из 8',46,'ser',red);wrap(514,364,'окон: при этом у AR(10) выше нормированная ошибка первых разностей.',390,18)
wrap(44,453,'Сравнение при длине 200 отсчётов. Восемь окон относятся к одной записи.',865,16,'s',muted)
end('Материалы статьи и независимой проверки [1–2]. Литература к статье [3–5].')
header('ВКР  /  РАБОЧАЯ ФОРМУЛИРОВКА','От качества заполнения к точности итога')
wrap(44,168,'Алгоритм интервального оценивания интегральных показателей временных рядов с пропусками',855,31,'ser',ink,42)
block(299,'В статье','Сравнили восстановленные отсчёты с сохранённым оригиналом.')
block(373,'В ВКР','По доступным измерениям найти все возможные значения суммы за период при заданной регулярности сигнала.')
txt(44,472,'Результат к защите: математическое обоснование, алгоритм и программный модуль.',17,'b',teal)
end()
header('ПРИЛОЖЕНИЯ','Один математический вопрос в трёх областях')
for y,l,a,b in [(159,'Углеродный обмен','Поток CO₂ → обмен за сутки','Может ли пропуск изменить знак итогового обмена? [6, 12]'),(275,'Солнечная энергетика','Облучённость → энергия излучения на м²','С какой точностью известна суточная сумма? [7]'),(391,'Гидрология','Расход воды → объём стока','Какой диапазон объёмов совместим с показаниями гидропоста? [8]')]:
 txt(44,y,l,18,'b',teal);txt(312,y,a,21,'ser');wrap(312,y+34,b,592,17);line(44,y+75,916,y+75,'#D7DFD8')
end('Источники подтверждают задачи с пропусками. Применимость предлагаемого алгоритма требует проверки.')
header('ПОСТАНОВКА  /  ДАННЫЕ И ЦЕЛЬ','Какие значения суммы допускают наблюдения?')
block(155,'Наблюдения','На сетке t₁ < … < tₙ известны значения yⱼ в узлах j ∈ O. Множество O непусто, маска пропусков известна.')
block(236,'Искомая величина','S(x) = Σᵢ wᵢ xᵢ,   wᵢ ≥ 0. Для потока xᵢ — среднее за интервал, wᵢ — его длительность с переводом единиц.')
block(324,'Допустимый класс C','xⱼ = yⱼ для j ∈ O. Для каждой пары узлов выполняется |xᵢ − xⱼ| ≤ K |tᵢ − tⱼ|^(α),   K ≥ 0,   0 < α ≤ 1.')
panel(414,'Найти S₋ = minₓ∈C S(x) и S₊ = maxₓ∈C S(x).',23)
end('Наблюдаемые значения фиксированы. Оценивается вклад пропусков при заданном классе сигналов.')
header('ФРАКТАЛЬНЫЙ АНАЛИЗ  /  МАСШТАБНАЯ РЕГУЛЯРНОСТЬ','Как длина пропуска влияет на неопределённость')
txt(44,155,'Один пропуск длины d',19,'b',teal)
wrap(44,196,'В непрерывном примере видны только два нулевых края. Верхняя и нижняя кривые достигают предельных интегралов.',413,18)
xx=44
for term,raised in [('R(d) = K d',False),('1+α',True),(' / [2',False),('α',True),(' (1 + α)]',False)]:
 sz=14 if raised else 24
 txt(xx,315-(10 if raised else 0),term,sz,'ser');xx+=fm.stringWidth(term,'ser',sz)
wrap(44,356,'При удвоении длины пропуска радиус R увеличивается в 2 · 2ᵅ раза.',421,19,'b')
x0,x1=525,897; yy=280; amp=104;alpha=.65
p=c.beginPath();pts=[]
for i in range(101):
 u=i/100; v=(2*min(u,1-u))**alpha;pts.append((x0+(x1-x0)*u,amp*v))
p.moveTo(x0,H-yy)
for x,v in pts:p.lineTo(x,H-yy+v)
for x,v in pts[::-1]:p.lineTo(x,H-yy-v)
p.close();c.setFillColor(co(pale));c.setStrokeColor(co(teal));c.setLineWidth(2);c.drawPath(p,stroke=1,fill=1)
line(x0-12,yy,x1+8,yy,muted);dot(x0,yy);dot(x1,yy);txt(x0,yy+22,'0',13);txt(x1,yy+22,'d',14)
wrap(44,453,'Для графика непрерывной α-гёльдеровой функции размерность Хаусдорфа ≤ 2 − α. Это верхняя граница размерности; α на конечной сетке задаёт допущение модели. [9]',860,15,'s',muted,20)
end()
header('АЛГОРИТМ  /  ТОЧНЫЕ ГРАНИЦЫ ПРИ ЗАДАННЫХ K, α','От измерений к решению о точности')
block(154,'1. Проверить класс','Каждая пара наблюдений должна удовлетворять ограничению. При нарушении вернуть конфликтующую пару.')
block(237,'2. Найти огибающие','ℓᵢ = maxⱼ∈O (yⱼ − K|tᵢ − tⱼ|^(α))\n'.strip())
txt(305,269,'uᵢ = minⱼ∈O (yⱼ + K|tᵢ − tⱼ|^(α))',19)
block(326,'3. Вычислить границы','S₋ = Σᵢ wᵢ ℓᵢ,   S₊ = Σᵢ wᵢ uᵢ. Обе огибающие допустимы; при wᵢ ≥ 0 обе границы достижимы.')
block(420,'4. Сравнить с допуском','Оценка m = (S₊ + S₋)/2 минимизирует худшую абсолютную ошибку. Допуск ε выполнен, если R = (S₊ − S₋)/2 ≤ ε.')
end('Математический ориентир: оптимальное интегрирование липшицевых функций [10].')
header('ИССЛЕДОВАТЕЛЬСКИЙ ВОПРОС','Как выбрать K, если он неизвестен?')
wrap(44,157,'Гипотеза: при сопоставимой частоте покрытия масштабная модель даст более узкие интервалы, чем эмпирическая оценка по псевдопропускам.',857,21,'ser')
block(255,'Калибровка','Зафиксировать α. Для каждого калибровочного примера найти минимальный K, при котором класс совместим и S истинного ряда входит в интервал.')
block(352,'Выбор параметра','Использовать верхний квантиль полученных K. Уровень покрытия и правило отбора блоков задать до теста.')
wrap(44,447,'Интервал с подобранным K требует проверки переноса на новые станции. Близкий вопрос оценки без эталона исследуют Farjallah и соавт. [11].',856,16,'s',muted)
end('Калибровка и её возможный самостоятельный вклад подлежат литературному аудиту.')
header('ПРОГРАММНОЕ ОБЕСПЕЧЕНИЕ  /  МАКЕТ','Что увидит пользователь')
bg(44,131,872,327,'#FFFFFF');bg(44,131,872,42,teal);txt(60,158,'Оценка суммы по неполной записи',19,'b','#FFFFFF')
txt(63,207,'Входной ряд',17,'b');txt(63,237,'Время t         0      1      2      3      4',16);txt(63,267,'Значение      0      ·       ·       ·      0',16)
txt(63,305,'α = 1     K = 1     wᵢ = 1',17);txt(63,335,'Допуск ε = 3 усл. ед.',17)
bg(60,359,415,74,pale);txt(74,384,'Возможная сумма   [−4; 4]',19,'b');txt(74,414,'Радиус 4 > 3. Точность недостаточна.',16,'s',red)
for i in range(5):txt(540+i*78,400,str(i),12)
line(535,287,863,287,'#AABAB2')
for s,color in [(1,teal),(-1,red)]:
 pts=[(545+78*i,287-s*v*37) for i,v in enumerate([0,1,2,1,0])]
 for a,b in zip(pts,pts[1:]):line(*a,*b,color,2.7)
 for x,y in pts:dot(x,y,3,color)
txt(538,202,'Две допустимые траектории',16,'b');txt(548,427,'Номер отсчёта',14,'s',muted)
txt(45,482,'Учебный пример, рассчитанный по формулам. Это эскиз будущего интерфейса.',15,'s',muted)
end()
header('ПЛАН ВКР','Что предстоит сделать и предъявить на защите')
for y,n,t,desc in [(150,'01','Уточнить вклад','Проверить ближайшие алгоритмы и согласовать постановку с руководителем, 05 и 00.'),(229,'02','Обосновать алгоритм','Доказать достижимость границ и минимаксность середины. Проверить крайние случаи.'),(311,'03','Реализовать модуль','Python-пакет: ряд и маска на входе, границы, допуск, график и отчёт на выходе.'),(393,'04','Провести один тест','Один датасет потоков. Отделить станции разработки, калибровки и теста. Скрывать только известные измерения.')]:
 txt(44,y,n,16,'b',teal);txt(93,y,t,19,'b');wrap(370,y,desc,537,17)
wrap(44,469,'Критерий: покрытие и средняя ширина на новых станциях против интервалов ошибок Linear и модели с α = 1. Ширину сравниваем при сопоставимом покрытии.',867,14,'s',muted,19)
end('До решения 00 — проект постановки. Новых экспериментальных результатов по ВКР пока нет.')
def ref(y,i,author,title,url,label):
 txt(45,y,'['+str(i)+']',15,'b',teal)
 txt(93,y,author,16,'b')
 y=wrap(93,y+25,title,816,15,'s',ink,19)
 link(93,y+19,label,url,12)
header('ИСТОЧНИКИ  /  СТАТЬЯ','Рукопись, аудит и три работы об импутации')
ref(134,1,'К. Прозорова','Восстановление сигнала акселерометра при замирании датчика: ошибка значений и ошибка приращений.','https://github.com/kr13t1/ts-reliability-lab/pull/44','github.com/kr13t1/ts-reliability-lab/pull/44')
ref(220,2,'Лаборатория надёжности временных рядов','Проверенные результаты и материалы независимого аудита.','https://github.com/kr13t1/ts-reliability-lab/pull/41','github.com/kr13t1/ts-reliability-lab/pull/41')
ref(286,3,'M. Khayati, A. Lerner, Z. Tymchenko, P. Cudré-Mauroux (2020)','Mind the Gap: An Experimental Evaluation of Imputation of Missing Values Techniques in Time Series.','https://www.vldb.org/pvldb/vol13/p768-khayati.pdf','vldb.org/pvldb/vol13/p768-khayati.pdf')
ref(358,4,'A. A. Toye, A. Celik, S. Kleinberg (2025)','Benchmarking Missing Data Imputation Methods for Time Series Using Real-World Test Cases.','https://proceedings.mlr.press/v287/toye25a.html','proceedings.mlr.press/v287/toye25a.html')
ref(430,5,'D. Salfrán, P. Jordan, M. Spiess (2016)','Missing Data: On Criteria to Evaluate Imputation Methods. Discussion Paper No. 4.','https://www.psy.uni-hamburg.de/arbeitsbereiche/forschungsmethoden-und-statistik/download/salfranjordanspiess2016.pdf','Universität Hamburg · полный текст')
end()
header('ИСТОЧНИКИ  /  ПРИЛОЖЕНИЯ','Пропуски в измерениях потоков')
ref(150,6,'A. D. Richardson, D. Y. Hollinger (2007)','A method to estimate the additional uncertainty in gap-filled NEE resulting from long gaps in the CO₂ flux record.','https://research.fs.usda.gov/treesearch/13267','research.fs.usda.gov/treesearch/13267')
ref(248,7,'P. Blanc, R. Amaro e Silva (2023)','Framework for Benchmarking of GHI Gap-Filling Methods. IEA PVPS Task 16.','https://iea-pvps.org/wp-content/uploads/2023/06/Report-IEA-PVPS-T16-03-2023-Framework-for-benchmarking-of-GHI-gap-filling-methods-1.pdf','IEA PVPS · отчёт и протокол проверки суточных сумм')
ref(333,8,'Y. Zhou, Q. Tang, G. Zhao (2023)','Gap infilling of daily streamflow data using a machine learning algorithm (MissForest) for impact assessment of human activities.','https://doi.org/10.1016/j.jhydrol.2023.130404','doi.org/10.1016/j.jhydrol.2023.130404')
ref(425,12,'Y. Liu, B. Lucas, D. D. Bergl, A. D. Richardson (2025)','Robust filling of extra-long gaps in eddy covariance CO₂ flux measurements from a temperate deciduous forest using eXtreme Gradient Boosting.','https://doi.org/10.1016/j.agrformet.2025.110438','doi.org/10.1016/j.agrformet.2025.110438')
end()
header('ИСТОЧНИКИ  /  МАТЕМАТИКА И РОДСТВЕННЫЕ МЕТОДЫ','Регулярность, интегрирование и оценка без эталона')
ref(158,9,'K. Falconer (2003)','Fractal Geometry: Mathematical Foundations and Applications. 2nd edition.','https://doi.org/10.1002/0470013850','doi.org/10.1002/0470013850')
ref(264,10,'I. Baran, E. D. Demaine, D. A. Katz (2008)','Optimally Adaptive Integration of Univariate Lipschitz Functions.','https://doi.org/10.1007/s00453-007-9093-7','doi.org/10.1007/s00453-007-9093-7')
ref(370,11,'R. Farjallah, B. Selim, B. Jaumard, S. Ali, G. Kaddoum (2025)','Evaluation of Missing Data Imputation for Time Series Without Ground Truth.','https://doi.org/10.1109/ICC52391.2025.11160761','doi.org/10.1109/ICC52391.2025.11160761')
end();c.save()
