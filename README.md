# Sewing Pattern Generator

A Python-based pattern drafting system that generates custom sewing patterns from body measurements.

The goal of the project is to automate traditional flat-pattern drafting techniques and produce production-ready pattern pieces in SVG format.



<p align="center">
  <img src="screenshots/full_bodice_pattern_2.png"
       alt="Back_Bodice_Pattern"
       width="1800">
</p>
<p align="center">
  <img src="screenshots/back_pattern.png"
       alt="Back_Bodice_Pattern"
       width="500">
</p>




Currently supported:

- Back bodice drafting
- Front bodice drafting

Planned features:
- Dart construction and manipulation
- Seam allowance generation
- SVG export
- Dart rotation and redistribution
- Princess seam conversion
- Sleeve drafting
- Skirt drafting
- A4 tiled PDF export
- Multi-size grading
- Dress form measurement libraries

---

## Example Workflow

Input measurements:

```python
{
    "bust": 36,
    "waist": 28,
    "shoulder_length": 4.5
}
```

↓

Generate pattern geometry

↓

Export SVG pattern

↓

Print and assemble

---

## Technologies

- Python
- SVGWrite
- Computational geometry
- Flat pattern drafting
- Conda

## Project Structure

```text
measurements/
patterns/
drafting/
drawing/
output/
```

## Setup

```bash
conda env create -f environment.yml
conda activate sewing-patterns
```