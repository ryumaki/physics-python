from vpython import *
import sys

scene = canvas()    
graph(title = 'べき乗関数<i>f</i>(x)=<i>x</i><sup>-1</sup>', xtitle = 'x', ytitle='<i>f</i>(x)',
      logx = True, logy = True, ymin = 0.1)
f1 = gcurve(color = color.red)

for x in arange(0.1, 10,0.1):
    f1.plot(x, x**-1)


try:
    while True:  # なんらかの重い処理 (for だったり while だったり。。。)
        pass  # ここに、Ctrl-C で止めたい処理を書く
except KeyboardInterrupt:
    # Ctrl-C を捕まえた！
    # print('interrupted!')
    # なにか特別な後片付けが必要ならここに書く
    sys.exit(0)