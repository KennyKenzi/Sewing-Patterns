import math
import svgwrite


def save_drawing(dwg, output_folder, filename):
    """Saves the SVG drawing to a file."""
    dwg.saveas(f"{output_folder}/{filename}")
    print(f"Drawing saved as {filename}")