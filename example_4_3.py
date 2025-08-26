from vpython import *
scene = canvas()
graph(title = 'ガウス関数<i>f</i>(x)=exp(-x<sup>p</sup>)', xtitle = 'x', ytitle='<i>f</i>(x)')
f1 = gcurve(color = color.red)
for X in arange(-5.0, 5.0, 0.1):
    f1.plot(X, exp(-X**2))

while True:
    pass