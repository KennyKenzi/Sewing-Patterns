import math


#square out from a line defined by two points, given a distance to square out.
#Direction is determine based on point 1 being top and point 2 being bottom we are squaring left/right from.
def square_out_from_line(point1, point2, distance, direction='right'):
    """Squares out from a line defined by two points, given a distance to square out."""
    # Calculate the direction vector of the line
    dx = point2[0] - point1[0]
    dy = point2[1] - point1[1]
    length = math.sqrt(dx**2 + dy**2)
    if length == 0:
        raise ValueError("The two points cannot be the same.")
    # Normalize the direction vector
    unit_dx = dx / length
    unit_dy = dy / length
    # Calculate the perpendicular vector (to the left)
    if direction == 'left':
        perp_dx = -unit_dy
        perp_dy = unit_dx
    elif direction == 'right':
        perp_dx = unit_dy
        perp_dy = -unit_dx
    else:
        raise ValueError("Direction must be 'left' or 'right'.")
    # Calculate the new point by moving from point2 in the direction of the perpendicular vector
    new_x = point2[0] + perp_dx * distance
    new_y = point2[1] + perp_dy * distance


    return (new_x, new_y)


def hypotenuse_point_on_line(point1, point2, point3, distance):
    """Given right angle formed by point 1,2,3 and a hyp of given length starting at point 1, find the point on the line defined by point 2 and 3 that is the given distance from point 1."""
    # Calculate th length of the line from point 1 to point 2
    dx_12 = point2[0] - point1[0]
    dy_12 = point2[1] - point1[1]
    length_12 = math.sqrt(dx_12**2 + dy_12**2)
    
    # Calculate the length of the line from point 1 to point 3, given the length of the hypotenuse and the length of point 1 to point 2
    length_13 = math.sqrt(distance**2 - length_12**2)
    # Calculate the direction vector from point 2 to point 3
    dx_23 = point3[0] - point2[0]
    dy_23 = point3[1] - point2[1]
    length_23 = math.sqrt(dx_23**2 + dy_23**2)
    if length_23 == 0:
        raise ValueError("Point 2 and Point 3 cannot be the same.")
    unit_dx_23 = dx_23 / length_23
    unit_dy_23 = dy_23 / length_23
    # Calculate the new point by moving from point 2 in the direction of the line defined by point 2 and point 3 by the length calculated above
    new_x = point2[0] + unit_dx_23 * length_13
    new_y = point2[1] + unit_dy_23 * length_13
    return (new_x, new_y)

def extend_line(point1, point2, distance, ext=False):
    """Find point along the line defined by point 1 and point 2 that is the given distance from point 1(towards point 2) or point 2(if ext=True)."""
    # Calculate the direction vector from point 1 to point 2
    dx = point2[0] - point1[0]
    dy = point2[1] - point1[1]
    length = math.sqrt(dx**2 + dy**2)
    if length == 0:
        raise ValueError("Point 1 and Point 2 cannot be the same.")
    unit_dx = dx / length
    unit_dy = dy / length
    if ext:
        new_x = point2[0] + unit_dx * distance
        new_y = point2[1] + unit_dy * distance
    else:
        new_x = point1[0] + unit_dx * distance
        new_y = point1[1] + unit_dy * distance
    return (new_x, new_y)

def intersect_lines(line1_point1, line1_point2, line2_point1, line2_point2):
    """Find the intersection point of two lines defined by two points each."""
    # Line 1 represented as a1x + b1y = c1
    a1 = line1_point2[1] - line1_point1[1]
    b1 = line1_point1[0] - line1_point2[0]
    c1 = a1 * line1_point1[0] + b1 * line1_point1[1]

    # Line 2 represented as a2x + b2y = c2
    a2 = line2_point2[1] - line2_point1[1]
    b2 = line2_point1[0] - line2_point2[0]
    c2 = a2 * line2_point1[0] + b2 * line2_point1[1]

    determinant = a1 * b2 - a2 * b1

    if determinant == 0:
        raise ValueError("Lines do not intersect (they are parallel).")
    else:
        x = (b2 * c1 - b1 * c2) / determinant
        y = (a1 * c2 - a2 * c1) / determinant
        return (x, y)

def point_on_line(point1, point2, div):
    """Find a point on the line defined by point 1 and point 2 divided by the given value. For example, if div is 2, it will find the midpoint."""
    dx = point2[0] - point1[0]
    dy = point2[1] - point1[1]
    new_x = point1[0] + dx/div
    new_y = point1[1] + dy/div
    return (new_x, new_y)

def length_of_line(point1, point2):
    """Calculate the length of a line defined by two points."""
    dx = point2[0] - point1[0]
    dy = point2[1] - point1[1]
    return math.sqrt(dx**2 + dy**2)

def vertically_highest_point(point1, point2):
    """Return the point with the smallest y value (highest point) between two points."""
    return point1 if point1[1] < point2[1] else point2

def vertically_lowest_point(point1, point2):
    """Return the point with the largest y value (lowest point) between two points."""
    return point1 if point1[1] > point2[1] else point2

def rotated_dart_intersection(dart_origin, rotating_dart_point_1, rotating_dart_point_2, other_dart_point):
    """ rotate the dart defined by the dart origin and the two left dart points to find the intersection point with the midline(O-midpoint). This is used to find the intersection point of a rotated dart with a line defined by two points."""
    # Calculate the midpoint of the left dart points
    mid_dart = point_on_line(rotating_dart_point_1, other_dart_point, 2)
    # Find angle of rotation based on the dart origin with left dart point 1 and right dart point
    angle = math.atan2(other_dart_point[1] - dart_origin[1], other_dart_point[0] - dart_origin[0]) - math.atan2(rotating_dart_point_1[1] - dart_origin[1], rotating_dart_point_1[0] - dart_origin[0])
    #rotate line left_dart_point_1 to left_dart_point_2 around dart_origin by angle
    rotated_left_dart_point_1 = (dart_origin[0] + (rotating_dart_point_1[0] - dart_origin[0]) * math.cos(angle) - (rotating_dart_point_1[1] - dart_origin[1]) * math.sin(angle), dart_origin[1] + (rotating_dart_point_1[0] - dart_origin[0]) * math.sin(angle) + (rotating_dart_point_1[1] - dart_origin[1]) * math.cos(angle))
    rotated_left_dart_point_2 = (dart_origin[0] + (rotating_dart_point_2[0] - dart_origin[0]) * math.cos(angle) - (rotating_dart_point_2[1] - dart_origin[1]) * math.sin(angle), dart_origin[1] + (rotating_dart_point_2[0] - dart_origin[0]) * math.sin(angle) + (rotating_dart_point_2[1] - dart_origin[1]) * math.cos(angle))
    
    # Find the intersection point of the rotated left dart line with the line defined by dart_origin and mid_point
    intersection_point = intersect_lines(dart_origin, mid_dart, rotated_left_dart_point_1, rotated_left_dart_point_2)
    return intersection_point

def line_parallel(line1_point1, line1_point2, line2_point1):
    """Given a line defined by two points, find a point on a parallel line that passes through a third point."""
    # Calculate the direction vector of the original line
    dx = line1_point2[0] - line1_point1[0]
    dy = line1_point2[1] - line1_point1[1]
    # The parallel line will have the same direction vector, so we can use the third point to find a point on the parallel line
    new_point = (line2_point1[0] + dx, line2_point1[1] + dy)
    return new_point