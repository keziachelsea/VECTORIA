# VECTORIA: An Interactive Linear Algebra Website

VECTORIA is an interactive web application built with Python and Streamlit for the Linear Algebra Final Project. It lets users explore vector operations and geometric transformations through calculations, step-by-step explanations and graphical visualizations.

## Course

Linear Algebra 

## Team

Group 8 · Industrial Engineering · Batch 2025 · Class 2

| No. | Student ID | Full Name |
|---|---|---|
| 1 | 004202500092 | Kezia Chelsea M. T. |
| 2 | 004202500100 | Chrismades Elizabeth S. |
| 3 | 004202500113 | Sima Dewi S. |


## Features

### 1. Vector Operations and Visualization
- 8 operations: addition, subtraction, scalar multiplication, dot product, cross product, magnitude, angle between two vectors and vector projection.
- Interactive input for 2D and 3D vectors
- Contains formula, the numerical calculation, the result and a short interpretation.
- Interactive Plotly graphs with labelled axes, coordinates and legends. *The 3D graphs can be rotated, zoomed and panned.
- Step-by-step explanation and a PDF export of the calculation and graph.

### 2. Geometric Transformations
- Upload a PNG, JPG or JPEG image, or use the built-in demonstration image.
- 5 transformations: rotation, scaling, reflection, shearing and translation.
- Adjustable parameters for each transformation, with instant updates.
- The transformation matrix is shown for every transformation, including the 3 × 3 homogeneous form.
- Original and transformed images side by side, a corner-coordinate table and a coordinate-plane view.

## Technologies

Python, Streamlit, NumPy, Plotly, Pillow, pandas, Matplotlib and ReportLab.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Project structure

```
VECTORIA/
├── app.py            # Streamlit entry point
├── requirements.txt
├── core/             # mathematics (vector operations, transformations)
├── ui/               # styling, plots, PDF report
├── views/            # home, vector and transformation pages
└── assets/           # logo, demo image, team photos
```
