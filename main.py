
from measurements.Kenny_Duct import *
from config import *

from drawing.canvas import init_drawing
from drawing.export import save_drawing

from patterns.bodice.back import generate_back_bodice
from patterns.bodice.front import generate_front_bodice
from patterns.bodice.full import generate_full_bodice
# You would continue this for the other pattern types (skirt, sleeves, etc.) as needed


def main():

    name = form_name
    pattern_type = 'full_bodice'  # can be 'front_bodice', 'back_bodice', 'front_skirt', 'back_skirt', etc. depending on the pattern being generated
    rotate_waist_dart = 'side'  # can be 'side', 'shoulder', or 'none' depending on where you want to rotate the waist dart
    top_length = 'waist' #can be abdomen, hip, or waist depending on how long you want the pattern to be
    princess_seam = False #set to True if you want a princess seam, False for a straight seam
    #add another for multiple dart rotation options? like shoulder and side at the same time? or maybe just add a second one for the second dart rotation if needed



    #INITIALIZE THE CANVAS FOR DRAWING with config settings
    print("Starting pattern generation...")
    dwg = init_drawing(filename=form_name, size=DEFAULT_CANVAS_SIZE, viewBox=DEFAULT_VIEWBOX, white_background=WHITE_BACKGROUND)



    #GENERATE THE PATTERN BLOCK
    #Function to generate the pattern block based on the measurements
    if pattern_type == 'back_bodice':
        generate_back_bodice(dwg, form_name,back_measurements, both_measurements, DEFAULT_POINTS, eases, rotate_waist_dart, top_length, princess_seam)
    elif pattern_type == 'front_bodice':
        generate_front_bodice(dwg, form_name, front_measurements, both_measurements, DEFAULT_POINTS, eases, rotate_waist_dart, top_length, princess_seam)
    elif pattern_type == 'full_bodice':
        generate_full_bodice(dwg, form_name, back_measurements, front_measurements, both_measurements, DEFAULT_POINTS, eases, rotate_waist_dart, top_length, princess_seam)
    # You would continue this for the other pattern types (skirt, sleeves, etc.) as needed
    else:
        print(f"Pattern type '{pattern_type}' not recognized. Please choose a valid pattern type.")
        return


    #SAVE THE DRAWING
    saveas = f"{form_name}_{pattern_type}"
    save_drawing(dwg, OUTPUT_FOLDER, f"{saveas}.svg")
    print("Pattern generation completed.")



if __name__ == "__main__":
    main()