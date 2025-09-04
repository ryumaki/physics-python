from vpython import *
scene = canvas()
scene.forward = vector(0, 1,-1) 

G = 6.7e-11 # 万有引力定数
x0 = 1e11   # 初期位置
v0 = 2e4    # 初期スピード
R = 2e10    # 天体の半径
h = 5e4

b1 = sphere(pos = vector(-x0, 0, 0), radius = R, make_trail = True,  
            color = color.yellow, trail_type = 'curve', interval = 10, 
            retain = 1000)
b2 = sphere(pos = vector(x0, 0, 0), radius = R, make_trail = True,  
            color = color.red, trail_type = 'curve', interval = 10, 
            retain = 1000)
b3 = sphere(pos = vector(0, 0, 1.5 * x0), radius = R, make_trail = True,  
            color = color.white, trail_type = 'curve', interval = 10, 
            retain = 1000)

# 天体の質量
b1.mass = 5e30
b2.mass = 5e30
b3.mass = 5e30 

# 天体の運動量
b1.p = vector(0, -v0, 0) * b1.mass
b2.p = vector(0, v0, 0) * b2.mass
b3.p = vector(0, 0, -0.1 * v0) * b3.mass

while True:
    rate(100)
    r12 = b2.pos - b1.pos
    r23 = b3.pos - b2.pos
    r13 = b3.pos - b1.pos
    
    F12 = G * b1.mass * b2.mass * r12.hat / mag2(r12)
    F23 = G * b2.mass * b3.mass * r23.hat / mag2(r23)
    F13 = G * b1.mass * b3.mass * r13.hat / mag2(r13)
    
    b1.p = b1.p + (F12 + F13) * h
    b2.p = b2.p + (-F12 + F23) * h
    b3.p = b3.p + (-F13 - F23) * h
    
    b1.pos = b1.pos + (b1.p/b1.mass) * h
    b2.pos = b2.pos + (b2.p/b2.mass) * h
    b3.pos = b3.pos + (b3.p/b3.mass) * h