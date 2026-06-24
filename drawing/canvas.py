import math
import svgwrite


def init_drawing(filename, size = '30in', viewBox = 30, white_background = True):
    dwg = svgwrite.Drawing(filename, size=(size, size), viewBox=f"0 0 {viewBox} {viewBox}")
    if white_background:
        dwg.add(dwg.rect(insert=('0in', '0in'), size=('100%', '100%'), fill='white'))
    return dwg