from vpython import *
scene = canvas(center = vector(1.0, 1.0, 0.0), width = 400, 
               height = 400, range = 2)

# ボールの属性と初期条件
rd = 0.05 # ボールの半径
ball = sphere(radius = rd, color = color.red)
ball.pos = vector(1.0, 1.0, 0.0)      # ボールの初期位置
ball.vel = vector(0.0, 0.0, 0.0)      # ボールの初期速度
ball.accel = vector(0, -9.8, 0.0)     # ボールの加速度

# 座標軸
CW = color.white
curve(pos = [(0, 1.5, 0), (0, -0.2, 0)], color = CW)
label(pos = vector(-0.3, 1.5, 0), text = "y", color = CW, height = 20, 
      box = False)
label(pos = vector(-0.3, 0, 0), text = "0", color = CW, height = 20, 
      box = False)

# 地面
xb = 2
yb = 0.1
zb = 1

ground = box(pos = vector(1.0, 0, -0.2), length = xb, width = zb, 
             height = yb, color = color.green)

# 計算に必要な定数
h = 0.01
t = 0.0

# 時間発展ループ
while t < 15:
    rate(100)
    ball.pos = ball.pos + ball.vel * h
    ball.vel = ball.vel + ball.accel * h
    if ball.pos.y < rd:
        ball.vel = - ball.vel
    t = t + h