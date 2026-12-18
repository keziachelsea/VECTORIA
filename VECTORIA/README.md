# VECTORIA: An Interactive Linear Algebra Laboratory

*Explore vectors. Understand transformations. Visualize mathematics.*

VECTORIA is a Streamlit web application built for a Linear Algebra final project. It has two menus:

1. **Vector Operations and Visualization**: eight operations on 2D/3D vectors with formulas, numerical steps, interpretation and interactive Plotly plots.
2. **Geometric Transformations**: upload an image and apply rotation, scaling, reflection, shearing or translation, with the transformation matrix shown next to the result.

## Features

**Vector operations** (addition, subtraction, scalar multiplication, dot product, cross product, magnitude, angle between two vectors, projection)
- Numeric inputs for Vector A, Vector B and the scalar k; 2D/3D selector (the cross product is fixed to 3D).
- For every operation: formula, numerical substitution, result and a short interpretation.
- 2D Cartesian plots and interactive 3D plots (rotate, zoom, pan) with labelled axes, coordinate labels, legends and distinct colours.
- Clear messages for invalid cases: zero vectors, projection onto the zero vector, dimension mismatch. Cosine values are clamped to [-1, 1].

**Geometric transformations** (rotation, scaling, reflection, shearing, translation)
- PNG/JPG/JPEG upload with a built-in demonstration image and invalid-file handling.
- Adjustable parameters per transformation, updating the result instantly.
- Matrix display (symbolic, numeric and 3 x 3 homogeneous) plus a note on why translation needs homogeneous coordinates.
- Original and transformed images side by side, corner-coordinate table, coordinate-plane view, PNG download and a reset button.

## Project structure

```
VECTORIA/
├── app.py                  # Streamlit entry point and navigation
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/config.toml  # light theme
├── assets/                 # logo and demonstration image
├── core/                   # mathematics (no Streamlit code)
│   ├── vector_math.py      # the eight vector operations
│   ├── transforms.py       # matrices and image warping
│   ├── explain.py          # LaTeX formulas, steps and interpretations
│   └── formatting.py
├── ui/                     # styling, Plotly figures, helpers
├── views/                  # home, vector page, transformation page
└── tests/                  # unit tests and a headless app smoke test
```

## Team photos

Put the photos in `assets/team/` named `kezia.jpg`, `chrismades.jpg` and `sima.jpg` (`.png` and `.jpeg` also work). They appear in the circles on the home page; until then the cards show initials.

## Installation and local run (VS Code)

1. Open the `VECTORIA` folder in VS Code (File > Open Folder).
2. Open a terminal (Terminal > New Terminal) and create a virtual environment.

   Windows (PowerShell):
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
   macOS / Linux:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
   If PowerShell blocks the script, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` first.
3. Install the dependencies and start the app:
   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```
4. The app opens at http://localhost:8501.

### Run the tests (optional)

```bash
pip install pytest
python -m pytest -q
python tests/apptest_smoke.py
```

## Upload to GitHub

The `.gitignore` already excludes `venv/`, `.venv/`, caches and secrets. Keep your local `.venv`; it just must not be uploaded.

1. Create an empty repository on https://github.com (no README, no .gitignore), and copy its URL.
2. In the VS Code terminal, from the project folder:
   ```bash
   git init
   git add .
   git status
   ```
3. **Check `git status` before committing.** Neither `venv/` nor `.venv/` may appear in the list of files to be committed. You should see only `app.py`, `requirements.txt`, `README.md`, `.gitignore`, `.streamlit/`, `assets/`, `core/`, `ui/`, `views/` and `tests/`.
4. Commit and push:
   ```bash
   git commit -m "Initial commit - VECTORIA Linear Algebra Web App"
   git branch -M main
   git remote add origin YOUR_GITHUB_REPOSITORY_URL
   git push -u origin main
   ```

If a virtual environment was tracked by mistake, remove it from Git without deleting the folder:
```bash
git rm -r --cached venv
git rm -r --cached .venv
git commit -m "Stop tracking virtual environment"
git push
```
(Run only the line that matches your folder; an error saying the path did not match any files means it was not tracked.)

## Deploy on Streamlit Community Cloud

1. Go to https://share.streamlit.io and sign in with your GitHub account.
2. Click **Create app** and choose **Deploy a public app from GitHub**.
3. Select your repository, branch `main`, and main file path `app.py`.
4. Optionally choose a custom subdomain, then click **Deploy**.
5. Wait for the build to finish, then open the public URL and test every operation and transformation.
6. Copy the URL into your Word report. Pushing new commits to `main` redeploys the app automatically.

## Mathematical conventions

- Image coordinates are centred: the origin is the image centre, x points right, y points up. Positive angles rotate counter-clockwise.
- Every transformation is a 3 x 3 homogeneous matrix applied to (x, y, 1). The image is rendered by inverse mapping with bicubic interpolation; the canvas grows to fit the result.
- Combined shear is `M = V · H` (horizontal shear first, then vertical). With one factor at 0 it equals the standard single-shear matrix.
- Translation is shown on a canvas that also contains the original frame so the shift is visible.

## Tech stack

Python, Streamlit, NumPy, Plotly, Pillow, pandas, Matplotlib and ReportLab (PDF export).
