import svgwrite
import math
from config import *

from drawing import canvas

from .front import generate_front_bodice
from .back import generate_back_bodice

def generate_full_bodice(dwg, form_name, back_measurements, front_measurements, both_measurements, default_points, eases, rotate_waist_dart, top_length, princess_seam):
    # This function will generate the full bodice pattern block by combining the front and back bodice patterns using the provided measurements and eases
    # You would implement the logic to calculate the points and draw the pattern using dwg (the svgwrite Drawing object)
    # The rotate_waist_dart, top_length, and princess_seam parameters can be used to modify how the pattern is generated based on user preferences
    generate_front_bodice(dwg, form_name, front_measurements, both_measurements, default_points, eases, rotate_waist_dart, top_length, princess_seam)
    generate_back_bodice(dwg, form_name, back_measurements, both_measurements, default_points, eases, rotate_waist_dart, top_length, princess_seam)

    

