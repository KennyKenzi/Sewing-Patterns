import svgwrite
import math
from config import *

from drawing import *
from drafting import *


def generate_back_bodice(dwg, form_name, back_measurements, both_measurements, default_points, eases, rotate_waist_dart, top_length, princess_seam):
    """Generates the SVG elements for the back bodice pattern based on the provided measurements and configurations."""
    
    #store points and labels in a list to remove later if needed
    all_points = []
    all_labels = []
    construction_lines = []
    seam_lines = []
    pattern_lines = []


    A = (default_points['START'], 1)  # Starting point for the pattern, using the default x point from config
    #Origin point, A 
    point_A, label_A = register_point(dwg, A, 'A', text_position='left', fill='red', font_size=0.5)
    #Center Back full length, point B
    
    B = (A[0], A[1] + back_measurements['full_length_6'])  # Point B directly below A by the full length measurement
    point_B, label_B = register_point(dwg, B, 'B', text_position='left', fill='red', font_size=0.5)

    

    #LINE AB
    line_AB = add_line(dwg, start=A, end=B, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR)

    #across shoulder, point C
    C = (A[0] + back_measurements['across_shoulder_14'], A[1]) 
    point_C, label_C = register_point(dwg, C, 'C', text_position='right', fill='red', font_size=0.5)

    #LINE AC
    line_AC = add_line(dwg, start=A, end=C, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR)
    #squaring out from AC
    C_square_out = square_out_from_line(A, C, 3, direction='left')      
    line_C_square_out = add_line(dwg, start=C, end=C_square_out, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    #Center BAck Neck point D
    D = (A[0], A[1] + back_measurements['full_length_6'] - back_measurements['center_back_length_5'])
    point_D, label_D = register_point(dwg, D, 'D', text_position='left', fill='red', font_size=0.5)


    #LINE DB
    line_DB = add_line(dwg, start=D, end=B, stroke_width=PATTERN_LINE, stroke=CONSTRUCTION_COLOR)
 
    #squaring out from AD
    AD_square_out = square_out_from_line(A, D, 4, direction='right')
    line_AD_square_out = add_line(dwg, start=D, end=AD_square_out, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    #Back Waist Arc, point E
    E = (B[0] + back_measurements['back_arc_18'] + eases['back_arc_BE_ease'], B[1])
    point_E, label_E = register_point(dwg, E, 'E', text_position='right', fill='red', font_size=0.5)
    seam_allowance_E = (E[0] + eases['seam_allowance'], E[1]+eases['seam_allowance'])

    #LINE BE
    line_BE = add_line(dwg, start=B, end=E, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR)

    #squaring out from BE
    BE_square_out = square_out_from_line(B, E, 11, direction='right')
    line_BE_square_out = add_line(dwg, start=E, end=BE_square_out, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    #Across Back Neck, point F
    F = (A[0] + back_measurements['back_neck_12'] + eases['back_neck_AF_ease'], A[1])
    point_F, label_F = register_point(dwg, F, 'F', text_position='top-right', fill='red', font_size=0.5)

    #Line B to G
    right_angle_BC = (C[0],B[1])
    G = hypotenuse_point_on_line(B, right_angle_BC, C, distance=back_measurements['shoulder_slope_7'] + eases['shoulder_slope_BG_ease'])
    point_G, label_G = register_point(dwg, G, 'G', text_position='left', fill='red', font_size=0.5)
    line_BG = add_line(dwg, start=B, end=G, stroke_width=TRACE_LINE, stroke=CONSTRUCTION_COLOR)

    #Line F to H
    H = extend_line(F, G, distance=both_measurements['shoulder_length_13'] + back_measurements['shoulder_dart'])
    
    point_H, label_H = register_point(dwg, H, 'H', text_position='top', fill='red', font_size=0.5)
    line_FH = add_line(dwg, start=F, end=H, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR)

    #square down from FH
    FH_square_down = square_out_from_line(H, F, distance=3 , direction='right')
    FD_intersection = intersect_lines(D, AD_square_out, F, FH_square_down)
    line_FD_intersect = add_line(dwg, start=F, end=FD_intersection, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)
    


    #B to J waist arc+dart+ease
    J = (B[0]+back_measurements['waist_arc_19'] + back_measurements['dart_size'] + eases['waist_ease'], B[1])
    point_J, label_J = register_point(dwg, J, 'J', text_position='top-left',    fill='red', font_size=0.5)

    ###________________________________________###
    #WHERE TO PLACE DARTS from 0 to 1
    #B to I, dart placement
    if back_measurements['dart_position'] == 'default':
         # Default position is halfway between B and E
        position = point_on_line(B, J, 2) 
        position = position[0]-(back_measurements['dart_size']/2), position[1]

    elif back_measurements['dart_position'] < 0 or back_measurements['dart_position'] > 1:
         # If the dart position is out of bounds, default to halfway between B and E
        position = point_on_line(B, J, 2) 
        position = position[0]-(back_measurements['dart_size']/2), position[1]
        #HAVE ERROR MESSAGE HERE

    else:
        offset = back_measurements['waist_arc_19'] * back_measurements['dart_position']
        position = B[0] + offset, B[1]




    #DART LEGS PLACEMENT
    #Add point I for dart placement
    I = position
    point_I, label_I = register_point(dwg, I, 'I', text_position='bottom', fill='red', font_size=0.5)

    #I to K
    K = (I[0]+back_measurements['dart_size'], I[1])
    point_K, label_K = register_point(dwg, K, 'K', text_position='bottom', fill='red', font_size=0.5)

    #mid point of IK
    L = point_on_line(I, K, 2)
    point_L, label_L = register_point(dwg, L, 'L', text_position='bottom', fill='red', font_size=0.5)

    #square down from J to M
    M = square_out_from_line(B, J, distance=eases['back_side_waist_drop'], direction='left')
    point_M, label_M = register_point(dwg, M, 'M', text_position='bottom', fill='red', font_size=0.5)

    #M to N
    N = hypotenuse_point_on_line(M, E, BE_square_out, distance=both_measurements['side_length_11'])
    point_N, label_N = register_point(dwg, N, 'N', text_position='bottom', fill='red', font_size=0.5)
    line_MN = add_line(dwg, start=M, end=N, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR)


    #line L to O which is 1 inch less than the length of M to N
    length_MN = length_of_line(M, N)
    O = square_out_from_line(B, L, distance=length_MN - 1, direction='right')
    point_O, label_O = register_point(dwg, O, 'O', text_position='top', fill='red', font_size=0.5)

    #O to I, 1/8in extension
    I_extension = extend_line(O, I, distance=eases['back_dart_drop'], ext=True)
    point_I_extension = add_point(dwg, center=I_extension, fill='red')
    line_OI_extension = add_line(dwg, start=O, end=I_extension, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    #O to K, 1/8in extension
    K_extension = extend_line(O, K, distance=eases['back_dart_drop'], ext=True)
    point_K_extension = add_point(dwg, center=K_extension, fill='red')
    line_OK_extension = add_line(dwg, start=O, end=K_extension, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    #connect curve IB
    control_point_IB = point_on_line(I, B, 2)
    path_IB = add_quadratic_curve(dwg, start=I_extension, control=control_point_IB, end=B, stroke=PATTERN_COLOR, stroke_width=PATTERN_LINE)

    #connect curve KM
    control_point_KM = point_on_line(K_extension, (J[0],K_extension[1]), 2)
    path_KM = add_quadratic_curve(dwg, start=K_extension, control=control_point_KM, end=M, stroke=PATTERN_COLOR, stroke_width=PATTERN_LINE)


    #mid shoulder dart point, P
    P = point_on_line(F, H, 2)
    point_P, label_P = register_point(dwg, P, 'P', text_position='top', fill='red', font_size=0.5)
    #Line PO
    line_PO = add_line(dwg, start=P, end=O, stroke_width=TRACE_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    #shoulder dart extension from P to Q
    Q = extend_line(P, O, distance=eases['back_shoulder_dart_length'])
    point_Q, label_Q = register_point(dwg, Q, 'Q', text_position='bottom-right', fill='red', font_size=0.5)
    
    #left shoulder dart leg from Q to R
    R = extend_line(P, F, distance=(back_measurements['shoulder_dart']/2))
    point_R, label_R = register_point(dwg, R, 'R', text_position='bottom-left', fill='red', font_size=0.3)
    
    R_ext = extend_line(Q, R, distance=eases['shoulder_dart_extension'], ext=True)
    point_R_ext = add_point(dwg, center=R_ext, fill='red')
    line_QR_ext = add_line(dwg, start=Q, end=R_ext, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    R_2 = extend_line(P, H, distance=(back_measurements['shoulder_dart']/2))
    point_R_2, label_R_2 = register_point(dwg, R_2, 'R2', text_position='bottom-right', fill='red', font_size=0.3)

    length_QRext = length_of_line(Q, R_ext)
    R2_ext = extend_line(Q, R_2, distance=length_QRext)
    point_R2_ext = add_point(dwg, center=R2_ext, fill='red')
    line_QR2_ext = add_line(dwg, start=Q, end=R2_ext, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    #Connect curve F to Rext
    control_point_FRext = point_on_line(F, R, 2) 
    path_FRext = add_quadratic_curve(dwg, start=F, control=control_point_FRext, end=R_ext, stroke=PATTERN_COLOR, stroke_width=PATTERN_LINE)

    #Connect curve HR2ext
    control_point_HR2ext = point_on_line(H, R2_ext, 2)
    path_HR2ext = add_quadratic_curve(dwg, start=H, control=control_point_HR2ext, end=R2_ext, stroke=PATTERN_COLOR, stroke_width=PATTERN_LINE)

    #Finding point S on line DB.
    #It is a fraction so need to convert. e.g. 1/4 to 4 for the point on line function to work. The fraction is determined by how far along DB point S is. e.g. 1/4 means S is 1/4 of the way from D to B, 0.5 means S is halfway from D to B, etc.
    divi = 1/eases['back_neck_D_to_S']
    S = point_on_line(D, B, divi)
    point_S, label_S = register_point(dwg, S, 'S', text_position='left', fill='red', font_size=0.3)

    #line S to T
    T = square_out_from_line(A, S, distance=back_measurements['across_back_16']+eases['across_back_ST_ease'], direction='right')
    point_T, label_T = register_point(dwg, T, 'T', text_position='right', fill='red', font_size=0.3)
    line_ST = add_line(dwg, start=S, end=T, stroke_width=TRACE_LINE, stroke=CONSTRUCTION_COLOR)

    #HTN armhole curve
    path_HTN =back_armhole_curve(dwg, start=H, mid=T, end=N, stroke=PATTERN_COLOR, stroke_width=PATTERN_LINE, handle_length=eases['back_armhole_handle'])
    #add to storage lists

    #FD neck curve
    path_FD = back_neckline_curve(dwg, start=F, mid=FD_intersection, end=D, stroke=PATTERN_COLOR, stroke_width=PATTERN_LINE)
    
    #TRUE DARTS AT WAIST INTERSECTION
    if back_measurements['dart_position'] == 0:
        true_intersect_ILK = rotated_dart_intersection(O, K_extension, M, I_extension)
    else:
        true_intersect_ILK = rotated_dart_intersection(O, I_extension, B, K_extension)
    line_O_TrI = add_line(dwg, start=O, end=true_intersect_ILK, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)
    line_I_TrI = add_line(dwg, start=I_extension, end=true_intersect_ILK, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR)
    line_K_TrI = add_line(dwg, start=K_extension, end=true_intersect_ILK, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR)

    #TRUE DARTS AT SHOULDER INTERSECTION
    true_intersect_PRR2 = rotated_dart_intersection(Q, R2_ext, H, R_ext)
    line_Q_TrI = add_line(dwg, start=Q, end=true_intersect_PRR2, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)
    line_R_ext_TrI = add_line(dwg, start=R_ext, end=true_intersect_PRR2, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR)
    line_R2_ext_TrI = add_line(dwg, start=R2_ext, end=true_intersect_PRR2, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR)



    if INCLUDE_SEAM_ALLOWANCE:
        #CENTER BACK SEAM ALLOWANCE
        seam_allowance_B = (B[0] - eases['zipper_allowance'], B[1]+eases['seam_allowance']) 
        seam_allowance_D = (D[0] - eases['zipper_allowance'], D[1]-eases['seam_allowance'])
        seamline_DB = add_line(dwg, start=seam_allowance_D, end=seam_allowance_B, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)

        #SHOULDER SEAM ALLOWANCE
        seam_allowance_F = (F[0], F[1]-eases['seam_allowance'])
        seam_allowance_H = (H[0], H[1]-eases['seam_allowance'])
        #redo to extend on both side
        seam_allowance_F = extend_line(seam_allowance_H, seam_allowance_F, distance=eases['seam_allowance'], ext=True)
        seam_allowance_H = extend_line(seam_allowance_F, seam_allowance_H, distance=eases['seam_allowance'], ext=True)

        #SHOULDER DART SEAM ALLOWANCE
        seam_allowance_R = extend_line(Q, R, distance=eases['seam_allowance'], ext=True)
        seam_allowance_R2 = extend_line(Q, R_2, distance=eases['seam_allowance'], ext=True)
        seam_allowance_R_ext = extend_line(Q, R_ext, distance=eases['seam_allowance'], ext=True)
        seam_allowance_R2_ext = extend_line(Q, R2_ext, distance=eases['seam_allowance'], ext=True)
        seam_allowance_true_intersect_PRR2 = extend_line(Q, true_intersect_PRR2, distance=eases['seam_allowance'], ext=True)

        #adjust seam allowance for dart legs seamline
        seam_allowance_R_ext_i = extend_line(seam_allowance_R_ext, seam_allowance_true_intersect_PRR2, distance=eases['dart_seam_allowance'])  
        seam_allowance_R2_ext_i = extend_line(seam_allowance_R2_ext, seam_allowance_true_intersect_PRR2, distance=eases['dart_seam_allowance'])   
        temp_parallel = line_parallel(seam_allowance_R_ext, Q, seam_allowance_true_intersect_PRR2)
        seam_allowance_Q = intersect_lines(seam_allowance_R_ext, temp_parallel, Q, seam_allowance_true_intersect_PRR2)     
        seamline_QR_ext = add_line(dwg, start=seam_allowance_Q, end=seam_allowance_R_ext_i, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)
        seamline_QR2_ext = add_line(dwg, start=seam_allowance_Q, end=seam_allowance_R2_ext_i, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)
       
        seam_control_point_FRext = point_on_line(seam_allowance_F, seam_allowance_R, 2)
        seam_control_point_HR2ext = point_on_line(seam_allowance_H, seam_allowance_R2, 2)
        seampath_FRext = add_quadratic_curve(dwg, start=seam_allowance_F, control=seam_control_point_FRext, end=seam_allowance_R_ext, stroke=SEAM_COLOR, stroke_width=SEAM_LINE, stroke_dasharray=STROKE_DASH)
        seampath_HR2ext = add_quadratic_curve(dwg, start=seam_allowance_H, control=seam_control_point_HR2ext, end=seam_allowance_R2_ext, stroke=SEAM_COLOR, stroke_width=SEAM_LINE, stroke_dasharray=STROKE_DASH) 
        seamline_R_ext_TrI = add_line(dwg, start=seam_allowance_R_ext, end=seam_allowance_true_intersect_PRR2, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)
        seamline_R2_ext_TrI = add_line(dwg, start=seam_allowance_R2_ext, end=seam_allowance_true_intersect_PRR2, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)

        #NECKLINE SEAM ALLOWANCE
        temp_x = extend_line(FD_intersection, D, distance=eases['seam_allowance'])
        temp_y = extend_line(FD_intersection, F, distance=eases['seam_allowance'])
        seam_FD_intersection = (temp_x[0], temp_y[1])
        seampath_FD = back_neckline_curve(dwg, start=seam_allowance_F, mid=seam_FD_intersection, end=seam_allowance_D, stroke=SEAM_COLOR, stroke_width=SEAM_LINE, stroke_dasharray=STROKE_DASH)

        #ARMHOLE SEAM ALLOWANCES
        seam_allowance_T = (T[0]+eases['seam_allowance'], T[1])
        seam_allowance_N = (N[0]+eases['seam_allowance'], N[1])
        #need to adjust N
        extend_N = extend_line(M, N, distance=eases['seam_allowance'], ext=True)
        seam_allowance_N = (extend_N[0]+eases['seam_allowance'], extend_N[1])
        seampath_HTN = back_armhole_curve(dwg, start=seam_allowance_H, mid=seam_allowance_T, end=seam_allowance_N, stroke=SEAM_COLOR, stroke_width=SEAM_LINE, handle_length=eases['back_armhole_handle'], stroke_dasharray=STROKE_DASH) 

        #SIDE SEAM ALLOWANCES
        seam_allowance_M = (M[0]+eases['seam_allowance'], M[1]+eases['seam_allowance'])
        seamline_MN = add_line(dwg, start=seam_allowance_M, end=seam_allowance_N, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)  

        #WAIST DART SEAM ALLOWANCES
        seam_allowance_I = extend_line(O, I, distance=eases['seam_allowance'], ext=True)
        seam_allowance_K = extend_line(O, K, distance=eases['seam_allowance'], ext=True)
        seam_allowance_I_extension = extend_line(O, I_extension, distance=eases['seam_allowance'], ext=True)
        seam_allowance_K_extension = extend_line(O, K_extension, distance=eases['seam_allowance'], ext=True)
        seam_allowance_true_intersect_ILK = extend_line(O, true_intersect_ILK, distance=eases['seam_allowance'], ext=True)

        #adjust seam allowance for dart legs seamline
        seam_allowance_I_extension_i = extend_line(seam_allowance_I_extension, seam_allowance_true_intersect_ILK, distance=eases['dart_seam_allowance'])
        seam_allowance_K_extension_i = extend_line(seam_allowance_K_extension, seam_allowance_true_intersect_ILK, distance=eases['dart_seam_allowance'])

        temp_parallel = line_parallel(seam_allowance_I_extension, O, seam_allowance_I_extension_i)
        seam_allowance_O = intersect_lines(seam_allowance_I_extension, temp_parallel, O, seam_allowance_true_intersect_ILK)

        seamline_OI_extension = add_line(dwg, start=seam_allowance_O, end=seam_allowance_I_extension_i, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)
        seamline_OK_extension = add_line(dwg, start=seam_allowance_O, end=seam_allowance_K_extension_i, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)
        seamline_I_TrI = add_line(dwg, start=seam_allowance_I_extension_i, end=seam_allowance_true_intersect_ILK, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)
        seamline_K_TrI = add_line(dwg, start=seam_allowance_K_extension_i, end=seam_allowance_true_intersect_ILK, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)
        seam_control_point_IB = point_on_line(seam_allowance_I, seam_allowance_B, 2)
        seam_control_point_KM = point_on_line(seam_allowance_K, seam_allowance_M, 2)
        seam_control_point_KM = (seam_control_point_KM[0], seam_allowance_K[1])
        seampath_IB = add_quadratic_curve(dwg, start=seam_allowance_I_extension, control=seam_control_point_IB, end=seam_allowance_B, stroke=SEAM_COLOR, stroke_width=SEAM_LINE, stroke_dasharray=STROKE_DASH)
        seampath_KM = add_quadratic_curve(dwg, start=seam_allowance_K_extension, control=seam_control_point_KM, end=seam_allowance_M, stroke=SEAM_COLOR, stroke_width=SEAM_LINE, stroke_dasharray=STROKE_DASH)

        #add all seam lines to storage list
        seam_lines.extend([seamline_DB, seampath_FRext, seampath_HR2ext, seamline_R_ext_TrI, seamline_R2_ext_TrI, seampath_FD, seampath_HTN, seamline_MN, seamline_I_TrI, seamline_K_TrI, seampath_IB, seampath_KM, seamline_QR_ext, seamline_QR2_ext])



    #THIS IS FOR TESTING PURPOSES, WILL COME UP WITH A BETTER WAY TO HANDLE THIS LATER
    #Fill up the lists
    all_points.extend([point_A, point_B, point_C, point_D, point_E, point_F, point_G, point_H, point_I, point_I_extension, point_J, point_K, point_K_extension, point_L, point_M, point_N, point_O, point_P, point_Q, point_R, point_R_2, point_R_ext, point_R2_ext, point_S, point_T])
    all_labels.extend([label_A, label_B, label_C, label_D, label_E, label_F, label_G, label_H, label_I, label_J, label_K, label_L, label_M, label_N, label_O, label_P, label_Q, label_R, label_R_2, label_S, label_T])  
    construction_lines.extend([line_AB, line_AC, line_AD_square_out, line_BE, line_BE_square_out, line_BG, line_FH, line_FD_intersect,  line_PO, line_ST, line_C_square_out])
    pattern_lines.extend([line_DB, path_IB, path_KM, path_HTN, path_FD, line_I_TrI, line_K_TrI, line_R_ext_TrI, line_R2_ext_TrI, line_QR_ext, line_QR2_ext, line_MN, path_FRext, path_HR2ext, line_Q_TrI, line_O_TrI, line_OI_extension, line_OK_extension])

    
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
    #ADD PATTERN LABELS
    #Add Form Name

    #Add Direction of center front/back

    #Add direction of grainline

    #Add if on fold