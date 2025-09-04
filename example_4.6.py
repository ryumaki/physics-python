from vpython import *
import sys

scene = canvas()
graph(xtitle = 't', ytitle = 'y', height=600, width=600,
      xmin=-10, xmax=10, ymin=-10, ymax=10)
func1 = gcurve(color=color.blue, width=4, markers=True,
               marker_color=color.orange)

c=0.1

for t in arange(0, 30, 0.1):
    rate(50)
    func1.plot(pos = (0.5*exp(c*t)*cos(t), 0.5*exp(c*t)*sin(t) ))

try:
    while True:  # なんらかの重い処理 (for だったり while だったり。。。)
        pass  # ここに、Ctrl-C で止めたい処理を書く
except KeyboardInterrupt:
    # Ctrl-C を捕まえた！
    # print('interrupted!')
    # なにか特別な後片付けが必要ならここに書く
    sys.exit(0)