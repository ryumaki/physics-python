from vpython import *
import sys

scene = canvas(x = 0, y = 0, width = 600, height = 600, range = 10)

ball = sphere(radus= 1.0 ,color = color.red)
ball.pos = vector(0.0,0.0,0.0)
ball.vel = vector(1.0,1.0,0.0)

# 座標軸の描画
CW = color.white
curve(pos=[vector(-8,-2,0),vector(8,-2,0)],color=CW) # x軸 
label(pos=vector(8,-3,0),text='X',color=CW,height=20,box=False)
label(pos=vector(0,-3,0),text='0',color=CW,height=20,box=False)

h=0.1
t=0.0

while t<5:
    rate(200)
    ball.pos = ball.pos + ball.vel*h
    t = t + h



try:
    while True:  # なんらかの重い処理 (for だったり while だったり。。。)
        pass  # ここに、Ctrl-C で止めたい処理を書く
except KeyboardInterrupt:
    # Ctrl-C を捕まえた！
    # print('interrupted!')
    # なにか特別な後片付けが必要ならここに書く
    sys.exit(0)