from vpython import *
scene = canvas()
graph(title = 'sin(x)', xtitle = 'x', ytitle='f(x)')
f1 = gcurve(color = color.red)
for X in arange(0.0, 2.0*pi, 0.1):
    f1.plot(X, cos(X))

while True:
    pass