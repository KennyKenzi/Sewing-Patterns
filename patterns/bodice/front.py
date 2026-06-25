import svgwrite
import math
from config import *
from drawing import *
from drafting import *


def generate_front_bodice(dwg, form_name, front_measurements, both_measurements, default_points, eases, rotate_waist_dart, top_length, princess_seam):
    # This function will generate the front bodice pattern block using the provided measurements and eases
    # You would implement the logic to calculate the points and draw the pattern using dwg (the svgwrite Drawing object)
    # The rotate_waist_dart, top_length, and princess_seam parameters can be used to modify how the pattern is generated based on user preferences

        #store points and labels in a list to remove later if needed
    all_points = []
    all_labels = []
    construction_lines = []
    seam_lines = []
    pattern_lines = []


    #Origin point, A
    A = (default_points['END'], 1)
    point_A,label_A = register_point(dwg, A, 'A', text_position='right',  fill='red', font_size=0.5)

    #Center front full length point, B
    B = (A[0], A[1] + front_measurements['full_length_6']+ eases['full_length_front_ease'])
    point_B,label_B = register_point(dwg, B, 'B', text_position='right',  fill='red', font_size=0.5)

    #LINE AB
    line_AB = add_line(dwg, start=A, end=B, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR)

    #Across shoulder point, C
    C = (A[0] - front_measurements['across_shoulder_14'] + eases['across_shoulder_front_reduction'], A[1])
    point_C,label_C = register_point(dwg, C, 'C', text_position='left', fill='red', font_size=0.5)

    #LINE AC
    line_AC = add_line(dwg, start=A, end=C, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR)

    #square down from point C
    square_out_from_C = square_out_from_line(A, C, 3, direction='right')
    line_C_square_out = add_line(dwg, start=C, end=square_out_from_C, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    #B to D Center front neck
    D = (B[0], B[1]-front_measurements['center_front_length_5'])
    point_D,label_D = register_point(dwg, D, 'D', text_position='right', fill='red', font_size=0.5)

    #LINE BD
    line_BD = add_line(dwg, start=B, end=D, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR)

    #Square out from D
    square_out_from_D = square_out_from_line(A, D, 4, direction='left')
    line_D_square_out = add_line(dwg, start=D, end=square_out_from_D, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    #BE Bust Arc
    E = (B[0] - front_measurements['bust_arc_17'], B[1])
    point_E,label_E = register_point(dwg, E, 'E', text_position='left', fill='red', font_size=0.5)

    #LINE BE
    line_BE = add_line(dwg, start=B, end=E, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR)
    
    #square up from E
    square_out_from_E = square_out_from_line(B, E, 11, direction='left')
    line_E_square_out = add_line(dwg, start=E, end=square_out_from_E, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)


    #B to G Shoulder Slope
    G = hypotenuse_point_on_line(B,  (C[0], B[1]), C, front_measurements['shoulder_slope_7']+ eases['shoulder_slope_BG_ease'])
    point_G,label_G = register_point(dwg, G, 'G', text_position='left', fill='red', font_size=0.5)

    #add trace line from G to B
    line_GB = add_line(dwg, start=G, end=B, stroke_width=TRACE_LINE, stroke=CONSTRUCTION_COLOR)

    #G to H bust depth
    H = extend_line(G, B, front_measurements['bust_depth_9'], ext=False)
    point_H,label_H = register_point(dwg, H, 'H', text_position='top-right', fill='red', font_size=0.5)

    #G to I shoulder length
    I = hypotenuse_point_on_line(G, C, A, both_measurements['shoulder_length_13'])
    point_I,label_I = register_point(dwg, I, 'I', text_position='top', fill='red', font_size=0.5)

    #Line GI
    line_GI = add_line(dwg, start=G, end=I, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR)

    #square out from GI
    square_out_from_I = square_out_from_line(G, I, 5, direction='left')

    ID_intersection = intersect_lines(I, square_out_from_I, D, square_out_from_D)
    line_I_ID_intersection = add_line(dwg, start=I, end=ID_intersection, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    #BustLine from H to J
    J = (A[0], H[1])
    point_J,label_J = register_point(dwg, J, 'J', text_position='right', fill='red', font_size=0.5)

    #JK Bust Span
    K = extend_line(J, H, front_measurements['bust_span_10']+eases['bust_horizontal_apex_offset'], ext=False)
    point_K,label_K = register_point(dwg, K, 'K', text_position='top', fill='red', font_size=0.5)

    #Line JK
    line_JK = add_line(dwg, start=J, end=K, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR)

    #DL, half of DJ
    L = point_on_line(D, J, 2)
    point_L,label_L = register_point(dwg, L, 'L', text_position='right', fill='red', font_size=0.5)

    #L to M Across chest
    M = square_out_from_line(D, L, front_measurements['across_chest_15']+eases['across_chest_ease'], direction='left')
    point_M,label_M = register_point(dwg, M, 'M', text_position='left', fill='red', font_size=0.5)
    
    #Line LM
    line_LM = add_line(dwg, start=L, end=M, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR)

    #square 3in up and down from M
    square_up_from_M = square_out_from_line(L, M, 2, direction='left')
    square_down_from_M = square_out_from_line(L, M, 2, direction='right')
    line_square_out_M = add_line(dwg, start=square_up_from_M, end=square_down_from_M, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)


#----------------------------------------------------#
#DART POSITIONING
#MARK
#----------------------------------------------------#
    #B to F Dart Position
    if front_measurements['dart_position'] == 'default':
        F = (K[0],B[1])

    elif front_measurements['dart_position'] < 0 or front_measurements['dart_position'] > 1:
        F = (K[0],B[1])
    else:
        offset = front_measurements['waist_arc_19'] * front_measurements['dart_position']
        F = (B[0] - offset, B[1])

    point_F,label_F = register_point(dwg, F, 'F', text_position='top-right', fill='red', font_size=0.5)
    #square down from F
    #using 1 inch to the right to avoid overlapping with the dart leg when the dart is at the right edge of the waist arc.
    F_ext = square_out_from_line((B[0]+1, B[1]), F, eases['front_dart_drop'], direction='right')
    

    #I to N
    N = hypotenuse_point_on_line(I, (E[0],I[1]), E, front_measurements['new_strap_8']+eases['new_strap_8_ease'])
    point_N,label_N = register_point(dwg, N, 'N', text_position='bottom', fill='red', font_size=0.5)

    #Line IN
    line_IN = add_line(dwg, start=I, end=N, stroke_width=TRACE_LINE, stroke=CONSTRUCTION_COLOR)

    #sidelength NO
    O = (N[0], N[1] - both_measurements['side_length_11'])
    point_O,label_O = register_point(dwg, O, 'O', text_position='left', fill='red', font_size=0.5)

    #mark out dart N to P
    P = (N[0] - front_measurements['dart_size'], N[1])
    point_p = add_point(dwg, center=P, radius=0.03, fill='blue')

    #OP, update P with side length from O
    P = extend_line(O, P, both_measurements['side_length_11'], ext=False)
    point_P,label_P = register_point(dwg, P, 'P', text_position='left', fill='red', font_size=0.5)

    #Line OP
    line_OP = add_line(dwg, start=O, end=P, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR)

    #linePF
    line_PF = add_line(dwg, start=P, end=F_ext, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR)

    #PQ waist arc
    length_BF = length_of_line(B, F_ext)
    Q = extend_line(P, F_ext, front_measurements['waist_arc_19']+eases['waist_ease'] - length_BF, ext=False)
    point_Q,label_Q = register_point(dwg, Q, 'Q', text_position='bottom-left',  fill='red', font_size=0.5)

    #Dart leg KF
    line_KF = add_line(dwg, start=K, end=F_ext, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)
    length_KF = length_of_line(K, F_ext)
    
    #Dart leg KR through Q
    R = extend_line(K, Q, length_KF, ext=False)
    point_R,label_R = register_point(dwg, R, 'R', text_position='right', fill='red', font_size=0.5)

    #Line KR and KF
    line_KR = add_line(dwg, start=K, end=R, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    midpoint_FR = point_on_line(F_ext, R, 2)
    dart_point_k = extend_line(K, midpoint_FR, eases['bust_diagonal_apex_offset'], ext=False)
    point_k = add_point(dwg, center=dart_point_k, radius=0.03, fill='blue')

    #wierd logic for if R is above  or below Q.
    #if below, control point  midway between P and Q. 
    #if above find parallel line to PQ from R and use the midpoint of that line as the control point for the dart leg curve.
    if R[1] < Q[1]:
        parallel_point = line_parallel(Q, P, R)
        control_point = point_on_line(R, parallel_point, 2)
    else:
        control_point = point_on_line(P, Q, 2)

    path_PR = add_quadratic_curve(dwg, start=R, control=control_point, end=P, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR)

    #path BF
    control_point_BF = point_on_line(B, F, 2)
    path_BF = add_quadratic_curve(dwg, start=B, control=control_point_BF, end=F_ext, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR)

    #linekF and line kR
    line_kF = add_line(dwg, start=dart_point_k, end=F_ext, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)
    line_kR = add_line(dwg, start=dart_point_k, end=R, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)


    if front_measurements['dart_position'] == 0:
        waist_dart_TrI = rotated_dart_intersection(dart_origin=K, rotating_dart_point_1=R, rotating_dart_point_2=P, other_dart_point=F_ext)
    else:
        waist_dart_TrI = rotated_dart_intersection(dart_origin=K, rotating_dart_point_1=F_ext, rotating_dart_point_2=B, other_dart_point=R)
    
    #LineRTrI and LineFTrI
    line_R_TrI = add_line(dwg, start=R, end=waist_dart_TrI, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR)
    line_F_TrI = add_line(dwg, start=F_ext, end=waist_dart_TrI, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR)

    #NECKLINE 
    path_ID = front_neckline_curve(dwg, start=I, mid=ID_intersection, end=D, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR, handle_length= eases['front_neck_handle'])

    #ARMHOLE
    path_GMO = front_armhole_curve(dwg, start=G, mid=M, end=O, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR, handle_length= eases['front_armhole_handle'])
    

    ###SEAM ALLOWANCE
    if INCLUDE_SEAM_ALLOWANCE:

       #GMO
        seam_allowance_G = extend_line(I, G, distance=eases['seam_allowance'], ext=True)
        seam_allowance_G = (seam_allowance_G[0], seam_allowance_G[1]-eases['seam_allowance'])
        seam_allowance_O = extend_line(P, O, distance=eases['seam_allowance'], ext=True)
        seam_allowance_O = (seam_allowance_O[0]-eases['seam_allowance'], seam_allowance_O[1])
        seam_allowance_M = M[0] - eases['seam_allowance'], M[1]-eases['seam_allowance']

        seampath_GMO = front_armhole_curve(dwg, start=seam_allowance_G, mid=seam_allowance_M, end=seam_allowance_O, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, handle_length= eases['front_armhole_handle'], stroke_dasharray=STROKE_DASH)

        #IG
        seam_allowance_I = extend_line(G, I, distance=eases['seam_allowance'], ext=True)
        seam_allowance_I = (seam_allowance_I[0],seam_allowance_I[1] - eases['seam_allowance'])

        seamline_IG = add_line(dwg, start=seam_allowance_I, end=seam_allowance_G, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)

        #ID
        seam_allowance_D = D[0] + eases['front_zipper_allowance'], D[1]- eases['seam_allowance']
        seam_allowance_ID_intersection = extend_line(ID_intersection, I, distance=eases['seam_allowance'])
        seam_allowance_ID_intersection = (seam_allowance_ID_intersection[0] + eases['seam_allowance'], seam_allowance_ID_intersection[1])
        seampath_ID = front_neckline_curve(dwg, start=seam_allowance_I, mid=seam_allowance_ID_intersection, end=seam_allowance_D, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, handle_length= eases['front_neck_handle'], stroke_dasharray=STROKE_DASH)
       
        #DB
        seam_allowance_B = B[0] + eases['front_zipper_allowance'], B[1]+eases['seam_allowance']
        seamline_DB = add_line(dwg, start=seam_allowance_D, end=seam_allowance_B, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)

        #BF
        seam_allowance_F = F[0] , F[1]+eases['seam_allowance']
        seam_allowance_F_ext = extend_line(dart_point_k, F_ext, distance=eases['seam_allowance'], ext=True)
        seam_control_point_BF = point_on_line(seam_allowance_B, seam_allowance_F, 2)
        seampath_BF = add_quadratic_curve(dwg, start=seam_allowance_B, control=seam_control_point_BF, end=seam_allowance_F_ext, stroke=SEAM_COLOR, stroke_width=SEAM_LINE, stroke_dasharray=STROKE_DASH)    


        
        #RP
        seam_allowance_Q = extend_line(K, Q, distance=eases['seam_allowance'], ext=True)
        seam_allowance_P = extend_line(R, P, distance=eases['seam_allowance'], ext=True)
        seam_allowance_P = extend_line(seam_allowance_O, seam_allowance_P, distance=eases['seam_allowance'], ext=True)

        #FTrI
        seam_allowance_waist_dart_TrI = extend_line(dart_point_k, waist_dart_TrI, distance=eases['seam_allowance'], ext=True)
        seamline_F_TrI = add_line(dwg, start=seam_allowance_F_ext, end=seam_allowance_waist_dart_TrI, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)

        #RTrI
        seam_allowance_R = extend_line(dart_point_k, R, distance=eases['seam_allowance'], ext=True)
        parallel_point = line_parallel(R, P, seam_allowance_P)
        seam_allowance_R = intersect_lines(seam_allowance_P, parallel_point, seam_allowance_R, seam_allowance_waist_dart_TrI)

        seamline_R_TrI = add_line(dwg, start=seam_allowance_R, end=seam_allowance_waist_dart_TrI, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)


        #weird logic to find control point for if R is above or below Q. 
        if R[1] < Q[1]:
            parallel_point = line_parallel(seam_allowance_Q, seam_allowance_P, seam_allowance_R)
            control_point = point_on_line(seam_allowance_R, parallel_point, 2)
        else:
            control_point = point_on_line(seam_allowance_P, seam_allowance_Q, 2)

        seampath_RP = add_quadratic_curve(dwg, start=seam_allowance_R, control=control_point, end=seam_allowance_P, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)

        #OP
        seamline_OP = add_line(dwg, start=seam_allowance_O, end=seam_allowance_P, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)

        # #DART SEAM ALLOWANCE
        #To differentiate normal R and F seam, refer to the seam within the dart as seam_dart_R and seam_dart_F. This is to avoid confusion when drawing the dart seam allowance.
        seam_dart_R = extend_line(R, waist_dart_TrI, distance=eases['dart_seam_allowance'])
        seam_dart_R_i = extend_line(seam_allowance_R, seam_allowance_waist_dart_TrI, distance=eases['dart_seam_allowance'])
        parallel_point = line_parallel(dart_point_k, R, seam_dart_R)
        seam_allowance_dart_point_k = intersect_lines(seam_dart_R, parallel_point, dart_point_k, seam_allowance_waist_dart_TrI)
        
        #split into two
        seamline_R_dart_point_k = add_line(dwg, start=seam_dart_R, end=seam_allowance_dart_point_k, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)
        seamline_R_i_R = add_line(dwg, start=seam_dart_R_i, end=seam_dart_R, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)
        
        seam_dart_F = extend_line(F_ext, waist_dart_TrI, distance=eases['dart_seam_allowance'])
        seam_dart_F_i = extend_line(seam_allowance_F_ext, seam_allowance_waist_dart_TrI, distance=eases['dart_seam_allowance'])

        seamline_F_dart_point_k = add_line(dwg, start=seam_dart_F, end=seam_allowance_dart_point_k, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)
        seamline_F_i_F = add_line(dwg, start=seam_dart_F_i, end=seam_dart_F, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)



    #THIS IS FOR TESTING PURPOSES, WILL COME UP WITH A BETTER WAY TO HANDLE THIS LATER
    #Fill up the lists
    all_points.extend([point_A, point_B, point_C, point_D, point_E, point_F, point_G, point_H, point_I, point_J, point_K, point_L, point_M, point_N, point_O, point_P, point_Q, point_R, point_k, point_p])
    all_labels.extend([label_A, label_B, label_C, label_D, label_E, label_F, label_G, label_H, label_I, label_J, label_K, label_L, label_M, label_N, label_O, label_P, label_Q, label_R])
    construction_lines.extend([line_AB, line_AC, line_C_square_out, line_BE, line_GB, line_JK, line_LM, line_square_out_M, line_IN, line_PF,  line_I_ID_intersection, line_KR, line_KF, line_E_square_out, line_D_square_out])
    pattern_lines.extend([path_PR, path_BF, path_ID, path_GMO, line_OP, line_R_TrI, line_F_TrI, line_kR, line_kF, line_GI, line_BD])


    if not INCLUDE_CONSTRUCTION_LINES:
        for line in construction_lines:
            if line in dwg.elements:
                delete_line(dwg, line)
        for point in all_points:
            if point in dwg.elements:
                delete_point(dwg, point)
        for label in all_labels:
            if label in dwg.elements:
                delete_label(dwg, label)


    if FOR_LASER_CUTTING:
        for line in construction_lines:
            if line in dwg.elements:
                delete_line(dwg, line)
        for point in all_points:
            if point in dwg.elements:
                delete_point(dwg, point)
        for label in all_labels:
            if label in dwg.elements:
                delete_label(dwg, label)
        for lines in pattern_lines:
            if lines in dwg.elements:
                delete_line(dwg, lines)


    for label in all_labels:
        if label in dwg.elements:
            delete_label(dwg, label)