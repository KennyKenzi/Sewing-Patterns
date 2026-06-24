
from importlib.resources import path
import math
from drafting.geometry import extend_line, point_on_line
import svgwrite


point_radius = 0.1


def add_point(dwg, center, radius=0.05, fill='none', font_size=0.5):
    point = dwg.circle(center=center, r=radius, fill=fill)
    dwg.add(point)
    return point


#add label 
def add_label(dwg, text, position, text_position, font_size=0.4, fill='black'):
    """Adds a label to the SVG drawing at one of 8 positions around a point."""
    point_x = position[0]
    point_y = position[1]
    radius = point_radius  # This should match the radius used in add_point for consistent spacing

    if text_position == 'top':
        label_position = (point_x-font_size/3, point_y-(radius))
    elif text_position == 'bottom':
        label_position = (point_x-radius, point_y+(font_size))
    elif text_position == 'left':
        label_position = (point_x - (font_size), point_y+(font_size/2) -0.05)
    elif text_position == 'right':
        label_position = (point_x + radius, point_y+(font_size/2)-0.05)

    elif text_position == 'top-right':
        label_position = (point_x + radius, point_y - (radius))
    elif text_position == 'top-left':
        label_position = (point_x - (font_size - 0.05), point_y - (radius))
    elif text_position == 'bottom-right':
        label_position = (point_x + radius, point_y + (font_size))
    elif text_position == 'bottom-left':
        label_position = (point_x - (font_size - 0.1), point_y + (font_size))
    else:
        raise ValueError("Invalid text_position. Use 'top', 'bottom', 'left', or 'right'.")

    label = dwg.text(text, insert=label_position, fill=fill, font_size=font_size)
    dwg.add(label)
    return label





def add_point_label(dwg, center, radius=0.1, fill = 'none', label_text=None, text_position='top-right', font_size=0.5):
    """Add both a point and a label to the SVG drawing."""
    pass
 



#add line
def add_line(dwg, start, end, stroke='black', stroke_width=0.05, stroke_dasharray=None):
    """Adds a line between two points in the SVG drawing."""

    if stroke_dasharray:
        line = dwg.line(start=start, end=end, stroke=stroke, stroke_width=stroke_width, stroke_dasharray=stroke_dasharray)
    else:
        line = dwg.line(start=start, end=end, stroke=stroke, stroke_width=stroke_width)
    dwg.add(line)
    return line

def add_seam_line(dwg, start, end, stroke='black', stroke_width=0.05, stroke_dasharray="0.1 0.1"):
    """Adds a seam line between two points in the SVG drawing."""
    line = dwg.line(start=start, end=end, stroke=stroke, stroke_width=stroke_width, stroke_dasharray=stroke_dasharray)
    dwg.add(line)
    return line


def armhole_curve(dwg, start, mid, end, stroke='black', stroke_width=0.05, handle_length=2.5):
    """Adds a curve for the armhole between three points in the SVG drawing."""

    # Control points for the Bezier curve.
    control2 = point_on_line(dwg, start, mid, handle_length)
    control3 = extend_line(dwg, start, mid, distance=handle_length, ext=True)

    # Outer handles. extending by 1 from shoulder and 1 from end
    control1 = point_on_line(dwg, start, mid, 1)
    control4 = (end[0]-1, end[1])

    d = (
        f"M {start[0]} {start[1]} "
        f"C {control1[0]} {control1[1]} "
        f"{control2[0]} {control2[1]} "
        f"{mid[0]} {mid[1]} "
        f"C {control3[0]} {control3[1]} "
        f"{control4[0]} {control4[1]} "
        f"{end[0]} {end[1]}"
    )

    path = dwg.path(d=d, stroke=stroke, fill='none', stroke_width=stroke_width)
    dwg.add(path)

    return path

def add_armhole_seam_curve(dwg, start, mid, end, stroke='red', stroke_width=0.05, handle_length=2.5, stroke_dasharray="0.1 0.1"):
    """Adds a curve for the armhole seam between three points in the SVG drawing."""

    # Control points for the Bezier curve.
    control2 = point_on_line(dwg, start, mid, handle_length)
    control3 = extend_line(dwg, start, mid, distance=handle_length, ext=True)

    # Outer handles. extending by 1 from shoulder and 1 from end
    control1 = point_on_line(dwg, start, mid, 1)
    control4 = (end[0]-1, end[1])

    d = (
        f"M {start[0]} {start[1]} "
        f"C {control1[0]} {control1[1]} "
        f"{control2[0]} {control2[1]} "
        f"{mid[0]} {mid[1]} "
        f"C {control3[0]} {control3[1]} "
        f"{control4[0]} {control4[1]} "
        f"{end[0]} {end[1]}"
    )

    path = dwg.path(d=d, stroke=stroke, fill='none', stroke_width=stroke_width, stroke_dasharray=stroke_dasharray)
    dwg.add(path)

    return path



def neckline_curve(dwg, start, mid, end, stroke='black', stroke_width=0.05, handle_length=3/8):
    """Adds a curve for the neckline between three points in the SVG drawing."""
    curve_end = point_on_line(dwg, end, mid, 3)
    # Control points for the Bezier curve.
    control1 = extend_line(dwg, mid, start, distance=handle_length)
    control2 = extend_line(dwg, mid, curve_end, distance=handle_length)

    d = (
        f"M {start[0]} {start[1]} "
        f"C {control1[0]} {control1[1]} "
        f"{control2[0]} {control2[1]} "
        f"{curve_end[0]} {curve_end[1]}",
        f"L {end[0]} {end[1]}"
    )

    path = dwg.path(d=d, stroke=stroke, fill='none', stroke_width=stroke_width)
    dwg.add(path)

    return path

def add_neckline_seam_curve(dwg, start, mid, end, stroke='red', stroke_width=0.05, handle_length=3/8, stroke_dasharray="0.1 0.1"):
    """Adds a curve for the neckline seam between three points in the SVG drawing."""
    curve_end = point_on_line(dwg, end, mid, 3)
    # Control points for the Bezier curve.
    control1 = extend_line(dwg, mid, start, distance=handle_length)
    control2 = extend_line(dwg, mid, curve_end, distance=handle_length) 

    d = (
        f"M {start[0]} {start[1]} "
        f"C {control1[0]} {control1[1]} "
        f"{control2[0]} {control2[1]} "
        f"{curve_end[0]} {curve_end[1]}",
        f"L {end[0]} {end[1]}"
    )

    path = dwg.path(d=d, stroke=stroke, fill='none', stroke_width=stroke_width, stroke_dasharray=stroke_dasharray)
    dwg.add(path)

    return path



def add_quadratic_curve(dwg, start, control, end, stroke='black', stroke_width=0.05):
    """Adds a quadratic Bezier curve between two points with a control point in the SVG drawing."""
    d = (
        f"M {start[0]} {start[1]} "
        f"Q {control[0]} {control[1]} "
        f"{end[0]} {end[1]}"
    )

    path = dwg.path(d=d, stroke=stroke, fill='none', stroke_width=stroke_width)
    dwg.add(path)

    return path

def add_quadratric_seam_curve(dwg, start, control, end, stroke='red', stroke_width=0.05, stroke_dasharray="0.1 0.1"):
    """Adds a quadratic Bezier curve between two points with a control point in the SVG drawing."""
    d = (
        f"M {start[0]} {start[1]} "
        f"Q {control[0]} {control[1]} "
        f"{end[0]} {end[1]}"
    )

    path = dwg.path(d=d, stroke=stroke, fill='none', stroke_width=stroke_width, stroke_dasharray=stroke_dasharray)
    dwg.add(path)

    return path






def delete_point(dwg, point):
    """Deletes a point from the SVG drawing."""
    dwg.elements.remove(point)

def delete_line(dwg, line):
    """Deletes a line from the SVG drawing."""
    dwg.elements.remove(line)

def delete_label(dwg, label):
    """Deletes a label from the SVG drawing."""
    dwg.elements.remove(label)