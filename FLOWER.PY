from turtle import *
import colorsys

# Configuración inicial
bgcolor("black")
speed(0)
tracer(10)   # acelera el dibujo
pensize(2)
h = 0

def dibujo(a, n):
    circle(5+n, 60)
    left(a)
    circle(5+n, 60)

# Bucle principal
for i in range(360):
    c = colorsys.hsv_to_rgb(h, 1, 1)  # colores en degradado
    h += 0.008
    pencolor(c)  # ahora solo línea, sin relleno
    dibujo(90, i/2)
    penup()
    dibujo(160, i*1.2)
    pendown()

done()
