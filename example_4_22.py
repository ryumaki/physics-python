from vpython import *
import sys

scene = canvas(x = 0, y = 0, width = 600, height = 600, range = 8)
scene.up = vector(0, 0, 1)
scene.forward = vector(0.3, -1, -0.5)
sphere(pos = vector(0, 0, 2), radius = 2, color = color.white)  # 頭
sphere(pos = vector(0, 0, -2), radius = 3, color = color.white) # 体 
sphere(pos = vector(0, 2, 2), radius = 0.3, color = color.red)  # 鼻
sphere(pos = vector(1., 1.7, 2.5), radius = 0.2, color = color.black)  # 右目
sphere(pos = vector(-1., 1.7, 2.5), radius = 0.2, color = color.black) # 左目 
cone(pos = vector(0,0,3), axis = vector(0, 0, 1), length = 3, radius = 1.3, 
     color = color.blue) # 帽子
cylinder(pos = vector(0, 0, -2.5), axis = vector(-1, 0, 1.2), length = 6, 
         radius = 0.15, texture = textures.wood) # 腕
cylinder(pos = vector(0, 0, -2.5), axis = vector(1, 0, 1.2), length = 6, 
         radius = 0.15, texture = textures.wood) # 腕
ring(pos = vector(0, 0, 0.6), axis = vector(0, 0, 1), radius = 1.6, 
     color = color.red, thickness = 0.5) # マフラー
box(pos = vector(-1, 1.9, 0), axis = vector(1, -1, -1.5), up = vector(1, 1, 0.), 
    length = 0.3, height = 1.1, width = 1.5, color = color.red) # マフラー

try:
    while True:  # なんらかの重い処理 (for だったり while だったり。。。)
        pass  # ここに、Ctrl-C で止めたい処理を書く
except KeyboardInterrupt:
    # Ctrl-C を捕まえた！
    # print('interrupted!')
    # なにか特別な後片付けが必要ならここに書く
    sys.exit(0)