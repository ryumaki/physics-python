from vpython import *
import sys
scene=canvas()
scene2=canvas()
sphere(canvas=scene)
box(canvas=scene2)

try:
    while True:  # なんらかの重い処理 (for だったり while だったり。。。)
        pass  # ここに、Ctrl-C で止めたい処理を書く
except KeyboardInterrupt:
    # Ctrl-C を捕まえた！
    # print('interrupted!')
    # なにか特別な後片付けが必要ならここに書く
    sys.exit(0)