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
    point_A = add_point(dwg, A, radius=0.1, fill='red')  # Point A at the starting point
    label_A = add_label(dwg, 'A', A, text_position='left')  
    #Center Back full length, point B
    
    B = (A[0], A[1] + back_measurements['full_length_6'])  # Point B directly below A by the full length measurement
    point_B = add_point(dwg, B, fill='red')  # Point B directly below A by the full length measurement
    label_B = add_label(dwg, 'B', B, text_position='left')

    

    #LINE AB
    line_AB = add_line(dwg, start=A, end=B, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR)

    #across shoulder, point C
    C = (A[0] + back_measurements['across_shoulder_14'] + eases['across_shoulder'], A[1]) 
    point_C = add_point(dwg, C, fill='red')  
    label_C = add_label(dwg, 'C', C, text_position='right')

    #LINE AC
    line_AC = add_line(dwg, start=A, end=C, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR)
    #squaring out from AC
    C_square_out = square_out_from_line(dwg, A, C, 3, direction='left')      
    line_C_square_out = add_line(dwg, start=C, end=C_square_out, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    #Center BAck Neck point D
    D = (A[0], A[1] + back_measurements['full_length_6'] - back_measurements['center_back_length_5'])
    point_D = add_point(dwg, D, fill='red')  
    label_D = add_label(dwg, 'D', D, text_position='left')


    #LINE DB
    line_DB = add_line(dwg, start=D, end=B, stroke_width=PATTERN_LINE, stroke=CONSTRUCTION_COLOR)
 
    #squaring out from AD
    AD_square_out = square_out_from_line(dwg, A, D, 4, direction='right')
    line_AD_square_out = add_line(dwg, start=D, end=AD_square_out, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    #Back Waist Arc, point E
    E = (B[0] + back_measurements['back_arc_18'] + eases['back_arc_BE_ease'], B[1])
    point_E = add_point(dwg, E, fill='red')  
    label_E = add_label(dwg, 'E', E, text_position='right')
    seam_allowance_E = (E[0] + eases['seam_allowance'], E[1]+eases['seam_allowance'])

    #LINE BE
    line_BE = add_line(dwg, start=B, end=E, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR)

    #squaring out from BE
    BE_square_out = square_out_from_line(dwg, B, E, 11, direction='right')
    line_BE_square_out = add_line(dwg, start=E, end=BE_square_out, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    #Across Back Neck, point F
    F = (A[0] + back_measurements['back_neck_12'] + eases['back_neck_AF_ease'], A[1])
    point_F = add_point(dwg, F, fill='red')  
    label_F = add_label(dwg, 'F', F, text_position='top-right')  

    #Line B to G
    right_angle_BC = (C[0],B[1])
    G = hypotenuse_point_on_line(dwg, B, right_angle_BC, C, distance=back_measurements['shoulder_slope_7'] + eases['shoulder_slope_BG_ease'])
    point_G = add_point(dwg, G, fill='red')
    label_G = add_label(dwg, 'G', G, text_position='left')
    line_BG = add_line(dwg, start=B, end=G, stroke_width=TRACE_LINE, stroke=CONSTRUCTION_COLOR)

    #Line F to H
    H = extend_line(dwg, F, G, distance=both_measurements['shoulder_length_13'] + back_measurements['shoulder_dart'])
    
    point_H = add_point(dwg, H, fill='red')
    label_H = add_label(dwg, 'H', H, text_position='top')
    line_FH = add_line(dwg, start=F, end=H, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR)

    #square doown from FH
    FH_square_down = square_out_from_line(dwg, H, F, distance=3 , direction='right')
    FD_intersection = intersect_lines(dwg, D, AD_square_out, F, FH_square_down)
    line_FD_intersect = add_line(dwg, start=F, end=FD_intersection, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)
    
    #B to I, dart placement
    if back_measurements['dart_position'] == 'default':
        position = back_measurements['waist_arc_19']/2 - back_measurements['dart_size']/2

    elif back_measurements['dart_position'] <= 0 or back_measurements['dart_position'] >= back_measurements['waist_arc_19']:
        position = back_measurements['waist_arc_19']/2 - back_measurements['dart_size']/2
    else:
        position = back_measurements['dart_position']


    #B to J waist arc+dart+ease
    J = (B[0]+back_measurements['waist_arc_19'] + back_measurements['dart_size'] + eases['waist_ease'], B[1])
    point_J = add_point(dwg, J, fill='red')
    label_J = add_label(dwg, 'J', J, text_position='top-left')


    #DART LEGS PLACEMENT
    #Add point I for dart placement
    I = (B[0]+position, B[1])
    point_I = add_point(dwg, I, fill='red', radius=0.03)
    label_I = add_label(dwg, 'I', I, text_position='bottom')

    #I to K
    K = (I[0]+back_measurements['dart_size'], I[1])
    point_K = add_point(dwg, K, fill='red', radius=0.03)
    label_K = add_label(dwg, 'K', K, text_position='bottom')

    #mid point of IK
    L = point_on_line(dwg, I, K, 2)
    point_L = add_point(dwg, L, fill='red', radius=0.03)
    label_L = add_label(dwg, 'L', L, text_position='bottom')

    #square down from J to M
    M = square_out_from_line(dwg, B, J, distance=eases['side_waist_drop'], direction='left')
    point_M = add_point(dwg, M, fill='red')
    label_M = add_label(dwg, 'M', M, text_position='bottom')

    #M to N
    N = hypotenuse_point_on_line(dwg, M, E, BE_square_out, distance=both_measurements['side_length_11'])
    point_N = add_point(dwg, N, fill='red')
    label_N = add_label(dwg, 'N', N, text_position='bottom')
    line_MN = add_line(dwg, start=M, end=N, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR)


    #line L to O which is 1 inch less than the length of M to N
    length_MN = length_of_line(M, N)
    O = square_out_from_line(dwg, B, L, distance=length_MN - 1, direction='right')
    point_O = add_point(dwg, O, fill='red', radius=0.03)
    label_O = add_label(dwg, 'O', O, text_position='top')

    #O to I, 1/8in extension
    I_extension = extend_line(dwg, O, I, distance=eases['back_dart_drop'], ext=True)
    point_I_extension = add_point(dwg, I_extension, fill='red', radius=0.03)
    line_OI_extension = add_line(dwg, start=O, end=I_extension, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    #O to K, 1/8in extension
    K_extension = extend_line(dwg, O, K, distance=eases['back_dart_drop'], ext=True)
    point_K_extension = add_point(dwg, K_extension, fill='red', radius=0.03)
    line_OK_extension = add_line(dwg, start=O, end=K_extension, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    #connect curve IB
    control_point_IB = point_on_line(dwg, I, B, 2)
    path_IB = add_quadratic_curve(dwg, start=I_extension, control=control_point_IB, end=B, stroke=PATTERN_COLOR, stroke_width=PATTERN_LINE)

    #connect curve KM
    control_point_KM = point_on_line(dwg, K_extension, (J[0],K_extension[1]), 2)
    path_KM = add_quadratic_curve(dwg, start=K_extension, control=control_point_KM, end=M, stroke=PATTERN_COLOR, stroke_width=PATTERN_LINE)


    #mid shoulder dart point, P
    P = point_on_line(dwg, F, H, 2)
    point_P = add_point(dwg, P, fill='red', radius=0.03)
    label_P = add_label(dwg, 'P', P, text_position='top')
    #Line PO
    line_PO = add_line(dwg, start=P, end=O, stroke_width=TRACE_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    #shoulder dart extension from P to Q
    Q = extend_line(dwg, P, O, distance=eases['back_shoulder_dart_length'])
    point_Q = add_point(dwg, Q, fill='red', radius=0.03)
    label_Q = add_label(dwg, 'Q', Q, text_position='bottom-right')
    
    #left shoulder dart leg from Q to R
    R = extend_line(dwg, P, F, distance=(back_measurements['shoulder_dart']/2))
    point_R = add_point(dwg, R, fill='red', radius=0.03)
    label_R = add_label(dwg, 'R', R, text_position='bottom-left', font_size=0.3)
    
    R_ext = extend_line(dwg, Q, R, distance=eases['shoulder_dart_extension'], ext=True)
    point_R_ext = add_point(dwg, R_ext, fill='red', radius=0.03)
    line_QR_ext = add_line(dwg, start=Q, end=R_ext, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    R_2 = extend_line(dwg, P, H, distance=(back_measurements['shoulder_dart']/2))
    point_R_2 = add_point(dwg, R_2, fill='red', radius=0.03)
    label_R_2 = add_label(dwg, 'R2', R_2, text_position='bottom-right', font_size=0.3)

    length_QRext = length_of_line(Q, R_ext)
    R2_ext = extend_line(dwg, Q, R_2, distance=length_QRext)
    point_R2_ext = add_point(dwg, R2_ext, fill='red', radius=0.03)
    line_QR2_ext = add_line(dwg, start=Q, end=R2_ext, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)

    #Connect curve F to Rext
    control_point_FRext = point_on_line(dwg, F, R, 2) 
    path_FRext = add_quadratic_curve(dwg, start=F, control=control_point_FRext, end=R_ext, stroke=PATTERN_COLOR, stroke_width=PATTERN_LINE)

    #Connect curve HR2ext
    control_point_HR2ext = point_on_line(dwg, H, R2_ext, 2)
    path_HR2ext = add_quadratic_curve(dwg, start=H, control=control_point_HR2ext, end=R2_ext, stroke=PATTERN_COLOR, stroke_width=PATTERN_LINE)

    #Finding point S on line DB.
    #It is a fraction so need to convert. e.g. 1/4 to 4 for the point on line function to work. The fraction is determined by how far along DB point S is. e.g. 1/4 means S is 1/4 of the way from D to B, 0.5 means S is halfway from D to B, etc.
    divi = 1/eases['back_neck_D_to_S']
    S = point_on_line(dwg, D, B, divi)
    point_S = add_point(dwg, S, fill='red', radius=0.03)
    label_S = add_label(dwg, 'S', S, text_position='left', font_size=0.3)

    #line S to T
    T = square_out_from_line(dwg,A, S, distance=back_measurements['across_back_16']+eases['across_back_ST_ease'], direction='right')
    point_T = add_point(dwg, T, fill='red', radius=0.03)
    label_T = add_label(dwg, 'T', T, text_position='right')
    line_ST = add_line(dwg, start=S, end=T, stroke_width=TRACE_LINE, stroke=CONSTRUCTION_COLOR)

    #HTN armhole curve
    path_HTN =armhole_curve(dwg, start=H, mid=T, end=N, stroke=PATTERN_COLOR, stroke_width=PATTERN_LINE, handle_length=eases['back_armhole_handle'])
    #add to storage lists

    #FD neck curve
    path_FD = neckline_curve(dwg, start=F, mid=FD_intersection, end=D, stroke=PATTERN_COLOR, stroke_width=PATTERN_LINE)
    
    #TRUE DARTS AT WAIST INTERSECTION
    true_intersect_ILK = rotated_dart_intersection(dwg, O, I_extension, B, K_extension)
    line_O_TrI = add_line(dwg, start=O, end=true_intersect_ILK, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)
    line_I_TrI = add_line(dwg, start=I_extension, end=true_intersect_ILK, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR)
    line_K_TrI = add_line(dwg, start=K_extension, end=true_intersect_ILK, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR)

    #TRUE DARTS AT SHOULDER INTERSECTION
    true_intersect_PRR2 = rotated_dart_intersection(dwg, Q, R2_ext, H, R_ext)
    line_Q_TrI = add_line(dwg, start=Q, end=true_intersect_PRR2, stroke_width=CONSTRUCTION_LINE, stroke=CONSTRUCTION_COLOR, stroke_dasharray=STROKE_DASH)
    line_R_ext_TrI = add_line(dwg, start=R_ext, end=true_intersect_PRR2, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR)
    line_R2_ext_TrI = add_line(dwg, start=R2_ext, end=true_intersect_PRR2, stroke_width=PATTERN_LINE, stroke=PATTERN_COLOR)



    if INCLUDE_SEAM_ALLOWANCE:
        #CENTER BACK SEAM ALLOWANCE
        seam_allowance_B = (B[0] - eases['zipper_allowance'], B[1]+eases['seam_allowance']) 
        seam_allowance_D = (D[0] - eases['zipper_allowance'], D[1]-eases['seam_allowance'])
        seamline_DB = add_seam_line(dwg, start=seam_allowance_D, end=seam_allowance_B, stroke_width=SEAM_LINE, stroke=SEAM_COLOR)

        #SHOULDER SEAM ALLOWANCE
        seam_allowance_F = (F[0], F[1]-eases['seam_allowance'])
        seam_allowance_H = (H[0], H[1]-eases['seam_allowance'])
        #redo to extend on both side
        seam_allowance_F = extend_line(dwg, seam_allowance_H, seam_allowance_F, distance=eases['seam_allowance'], ext=True)
        seam_allowance_H = extend_line(dwg, seam_allowance_F, seam_allowance_H, distance=eases['seam_allowance'], ext=True)

        #SHOULDER DART SEAM ALLOWANCE
        seam_allowance_R = extend_line(dwg, Q, R, distance=eases['seam_allowance'], ext=True)
        seam_allowance_R2 = extend_line(dwg, Q, R_2, distance=eases['seam_allowance'], ext=True)
        seam_allowance_R_ext = extend_line(dwg, Q, R_ext, distance=eases['seam_allowance'], ext=True)
        seam_allowance_R2_ext = extend_line(dwg, Q, R2_ext, distance=eases['seam_allowance'], ext=True)
        seam_allowance_true_intersect_PRR2 = extend_line(dwg, Q, true_intersect_PRR2, distance=eases['seam_allowance'], ext=True)

        #adjust seam allowance for dart legs seamline
        seam_allowance_R_ext_i = extend_line(dwg, seam_allowance_R_ext, seam_allowance_true_intersect_PRR2, distance=eases['dart_seam_allowance'])  
        seam_allowance_R2_ext_i = extend_line(dwg, seam_allowance_R2_ext, seam_allowance_true_intersect_PRR2, distance=eases['dart_seam_allowance'])   
        temp_parallel = line_parallel(seam_allowance_R_ext, Q, seam_allowance_true_intersect_PRR2)
        seam_allowance_Q = intersect_lines(dwg, seam_allowance_R_ext, temp_parallel, Q, seam_allowance_true_intersect_PRR2)     
        seamline_QR_ext = add_line(dwg, start=seam_allowance_Q, end=seam_allowance_R_ext_i, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)
        seamline_QR2_ext = add_line(dwg, start=seam_allowance_Q, end=seam_allowance_R2_ext_i, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)
       
        seam_control_point_FRext = point_on_line(dwg, seam_allowance_F, seam_allowance_R, 2)
        seam_control_point_HR2ext = point_on_line(dwg, seam_allowance_H, seam_allowance_R2, 2)
        seamline_FRext = add_quadratric_seam_curve(dwg, start=seam_allowance_F, control=seam_control_point_FRext, end=seam_allowance_R_ext, stroke=SEAM_COLOR, stroke_width=SEAM_LINE, stroke_dasharray=STROKE_DASH)
        seamline_HR2ext = add_quadratric_seam_curve(dwg, start=seam_allowance_H, control=seam_control_point_HR2ext, end=seam_allowance_R2_ext, stroke=SEAM_COLOR, stroke_width=SEAM_LINE, stroke_dasharray=STROKE_DASH) 
        seamline_R_ext_TrI = add_line(dwg, start=seam_allowance_R_ext, end=seam_allowance_true_intersect_PRR2, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)
        seamline_R2_ext_TrI = add_line(dwg, start=seam_allowance_R2_ext, end=seam_allowance_true_intersect_PRR2, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)

        #NECKLINE SEAM ALLOWANCE
        temp_x = extend_line(dwg, FD_intersection, D, distance=eases['seam_allowance'])
        temp_y = extend_line(dwg, FD_intersection, F, distance=eases['seam_allowance'])
        seam_FD_intersection = (temp_x[0], temp_y[1])
        seam_line_FD = add_neckline_seam_curve(dwg, start=seam_allowance_F, mid=seam_FD_intersection, end=seam_allowance_D, stroke=SEAM_COLOR, stroke_width=SEAM_LINE, stroke_dasharray=STROKE_DASH)

        #ARMHOLE SEAM ALLOWANCES
        seam_allowance_T = (T[0]+eases['seam_allowance'], T[1])
        seam_allowance_N = (N[0]+eases['seam_allowance'], N[1])
        #need to adjust N
        extend_N = extend_line(dwg, M, N, distance=eases['seam_allowance'], ext=True)
        seam_allowance_N = (extend_N[0]+eases['seam_allowance'], extend_N[1])
        seamline_HTN = add_armhole_seam_curve(dwg, start=seam_allowance_H, mid=seam_allowance_T, end=seam_allowance_N, stroke=SEAM_COLOR, stroke_width=SEAM_LINE, handle_length=eases['back_armhole_handle'], stroke_dasharray=STROKE_DASH) 

        #SIDE SEAM ALLOWANCES
        seam_allowance_M = (M[0]+eases['seam_allowance'], M[1]+eases['seam_allowance'])
        seamline_MN = add_line(dwg, start=seam_allowance_M, end=seam_allowance_N, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)  

        #WAIST DART SEAM ALLOWANCES
        seam_allowance_I = extend_line(dwg, O, I, distance=eases['seam_allowance'], ext=True)
        seam_allowance_K = extend_line(dwg, O, K, distance=eases['seam_allowance'], ext=True)
        seam_allowance_I_extension = extend_line(dwg, O, I_extension, distance=eases['seam_allowance'], ext=True)
        seam_allowance_K_extension = extend_line(dwg, O, K_extension, distance=eases['seam_allowance'], ext=True)
        seam_allowance_true_intersect_ILK = extend_line(dwg, O, true_intersect_ILK, distance=eases['seam_allowance'], ext=True)

        #adjust seam allowance for dart legs seamline
        seam_allowance_I_extension_i = extend_line(dwg, seam_allowance_I_extension, seam_allowance_true_intersect_ILK, distance=eases['dart_seam_allowance'])
        seam_allowance_K_extension_i = extend_line(dwg, seam_allowance_K_extension, seam_allowance_true_intersect_ILK, distance=eases['dart_seam_allowance'])

        temp_parallel = line_parallel(seam_allowance_I_extension, O, seam_allowance_I_extension_i)
        seam_allowance_O = intersect_lines(dwg, seam_allowance_I_extension, temp_parallel, O, seam_allowance_true_intersect_ILK)

        seamline_OI_extension = add_line(dwg, start=seam_allowance_O, end=seam_allowance_I_extension_i, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)
        seamline_OK_extension = add_line(dwg, start=seam_allowance_O, end=seam_allowance_K_extension_i, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)
        seamline_I_TrI = add_line(dwg, start=seam_allowance_I_extension_i, end=seam_allowance_true_intersect_ILK, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)
        seamline_K_TrI = add_line(dwg, start=seam_allowance_K_extension_i, end=seam_allowance_true_intersect_ILK, stroke_width=SEAM_LINE, stroke=SEAM_COLOR, stroke_dasharray=STROKE_DASH)
        seam_control_point_IB = point_on_line(dwg, seam_allowance_I, seam_allowance_B, 2)
        seam_control_point_KM = point_on_line(dwg, seam_allowance_K, seam_allowance_M, 2)
        seam_control_point_KM = (seam_control_point_KM[0], seam_allowance_K[1])
        seamline_IB = add_quadratric_seam_curve(dwg, start=seam_allowance_I_extension, control=seam_control_point_IB, end=seam_allowance_B, stroke=SEAM_COLOR, stroke_width=SEAM_LINE, stroke_dasharray=STROKE_DASH)
        seamline_KM = add_quadratric_seam_curve(dwg, start=seam_allowance_K_extension, control=seam_control_point_KM, end=seam_allowance_M, stroke=SEAM_COLOR, stroke_width=SEAM_LINE, stroke_dasharray=STROKE_DASH)

        #add all seam lines to storage list
        seam_lines.extend([seamline_DB, seamline_FRext, seamline_HR2ext, seamline_R_ext_TrI, seamline_R2_ext_TrI, seam_line_FD, seamline_HTN, seamline_MN, seamline_I_TrI, seamline_K_TrI, seamline_IB, seamline_KM, seamline_QR_ext, seamline_QR2_ext])




    #add all points and labels to storage lists
    all_points.extend([point_A, point_B, point_C, point_D, point_E, point_F, point_G, point_H, point_I, point_I_extension, point_J, point_K, point_K_extension, point_L, point_M, point_N, point_O, point_P, point_Q, point_R, point_R_2, point_R_ext, point_R2_ext, point_S, point_T])
    all_labels.extend([label_A, label_B, label_C, label_D, label_E, label_F, label_G, label_H, label_I, label_J, label_K, label_L, label_M, label_N, label_O, label_P, label_Q, label_R, label_R_2, label_S, label_T])  
    construction_lines.extend([line_AB, line_AC, line_AD_square_out, line_BE, line_BE_square_out, line_BG, line_FH, line_FD_intersect,  line_PO, line_ST, line_C_square_out])
    pattern_lines.extend([line_DB, path_IB, path_KM, path_HTN, path_FD, line_I_TrI, line_K_TrI, line_R_ext_TrI, line_R2_ext_TrI, line_QR_ext, line_QR2_ext, line_MN, path_FRext, path_HR2ext, line_Q_TrI, line_O_TrI, line_OI_extension, line_OK_extension])

    
    if not INCLUDE_CONSTRUCTION_LINES:
        for line in construction_lines:
            delete_line(dwg, line)
        for point in all_points:
            delete_point(dwg, point)
        for label in all_labels:
            delete_label(dwg, label)


    if FOR_LASER_CUTTING:
        for line in construction_lines:
            delete_line(dwg, line)
        for point in all_points:
            delete_point(dwg, point)
        for label in all_labels:
            delete_label(dwg, label)
        for lines in pattern_lines:
            delete_line(dwg, lines)



    
    # for line in construction_lines:
    #     delete_line(dwg, line)
    # for point in all_points:
    #     delete_point(dwg, point)
    # for label in all_labels:
    #     delete_label(dwg, label)