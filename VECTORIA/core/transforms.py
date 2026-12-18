"""Transformation matrices and image warping for the Geometric Transformations menu.

Coordinate convention (the one used in textbooks):
  * the origin is the CENTRE of the image,
  * x points right, y points UP,
  * positive angles rotate counter-clockwise.
Every transformation is stored as a 3x3 homogeneous matrix so that translation
and the linear maps can be composed and applied in exactly the same way.
"""
from __future__ import annotations

import numpy as np
from PIL import Image, ImageDraw, ImageOps

ROTATION, SCALING, REFLECTION, SHEARING, TRANSLATION = (
    "Rotation", "Scaling", "Reflection", "Shearing", "Translation")
TRANSFORMATIONS = [ROTATION, SCALING, REFLECTION, SHEARING, TRANSLATION]

REFLECTIONS = {
    "Across the x-axis": np.array([[1.0, 0.0], [0.0, -1.0]]),
    "Across the y-axis": np.array([[-1.0, 0.0], [0.0, 1.0]]),
    "Across the origin": np.array([[-1.0, 0.0], [0.0, -1.0]]),
    "Across the line y = x": np.array([[0.0, 1.0], [1.0, 0.0]]),
}

BACKGROUND = (247, 248, 252)  # canvas colour outside the image (#F7F8FC)


class TransformError(ValueError):
    """Raised for invalid transformation parameters or oversized results."""


class ImageError(ValueError):
    """Raised for unreadable or unsupported images."""


# ----------------------------------------------------------------- matrices
def rotation_matrix(deg: float) -> np.ndarray:
    t = np.radians(deg)
    c, s = np.cos(t), np.sin(t)
    return np.array([[c, -s], [s, c]])


def scaling_matrix(sx: float, sy: float) -> np.ndarray:
    return np.array([[sx, 0.0], [0.0, sy]])


def reflection_matrix(kind: str) -> np.ndarray:
    if kind not in REFLECTIONS:
        raise TransformError(f"Unknown reflection: {kind}")
    return REFLECTIONS[kind].copy()


def shear_matrices(shx: float, shy: float):
    """Return (horizontal, vertical, combined). Combined = vertical @ horizontal."""
    h = np.array([[1.0, shx], [0.0, 1.0]])
    v = np.array([[1.0, 0.0], [shy, 1.0]])
    return h, v, v @ h


def translation_matrix(tx: float, ty: float) -> np.ndarray:
    return np.array([[1.0, 0.0, tx], [0.0, 1.0, ty], [0.0, 0.0, 1.0]])


def to_homogeneous(m2: np.ndarray) -> np.ndarray:
    m3 = np.eye(3)
    m3[:2, :2] = m2
    return m3


def build_matrix(kind: str, p: dict) -> np.ndarray:
    """Return the 3x3 homogeneous matrix for a transformation and its parameters."""
    if kind == ROTATION:
        return to_homogeneous(rotation_matrix(p["angle"]))
    if kind == SCALING:
        return to_homogeneous(scaling_matrix(p["sx"], p["sy"]))
    if kind == REFLECTION:
        return to_homogeneous(reflection_matrix(p["reflection"]))
    if kind == SHEARING:
        return to_homogeneous(shear_matrices(p["shx"], p["shy"])[2])
    if kind == TRANSLATION:
        return translation_matrix(p["tx"], p["ty"])
    raise TransformError(f"Unknown transformation: {kind}")


def apply_to_points(m3: np.ndarray, pts) -> np.ndarray:
    """Apply a 3x3 homogeneous matrix to an (N, 2) array of points."""
    pts = np.asarray(pts, dtype=float)
    hom = np.hstack([pts, np.ones((len(pts), 1))])
    out = (m3 @ hom.T).T
    return out[:, :2]


# ------------------------------------------------------------------- images
def prepare_image(fileobj, max_side: int = 720) -> Image.Image:
    """Open an uploaded file as an RGB image, flatten transparency and cap its size."""
    try:
        img = Image.open(fileobj)
        img.load()
    except Exception as exc:  # noqa: BLE001 - any decoding failure is a user error
        raise ImageError("The file could not be read as an image. Upload a valid PNG, JPG or JPEG file.") from exc
    img = ImageOps.exif_transpose(img)
    if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
        rgba = img.convert("RGBA")
        base = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
        img = Image.alpha_composite(base, rgba)
    img = img.convert("RGB")
    if min(img.size) < 2:
        raise ImageError("The image is too small. Upload an image that is at least 2 × 2 pixels.")
    if max(img.size) > max_side:
        img.thumbnail((max_side, max_side), Image.Resampling.LANCZOS)
    return img


def make_demo_image(w: int = 520, h: int = 360) -> Image.Image:
    """Asymmetric demonstration image: every transformation is easy to recognise."""
    img = Image.new("RGB", (w, h), (244, 246, 251))
    d = ImageDraw.Draw(img)
    for x in range(0, w + 1, 40):
        d.line([(x, 0), (x, h)], fill=(225, 230, 240), width=1)
    for y in range(0, h + 1, 40):
        d.line([(0, y), (w, y)], fill=(225, 230, 240), width=1)
    cx, cy = w // 2, h // 2
    d.line([(0, cy), (w, cy)], fill=(119, 129, 150), width=2)
    d.line([(cx, 0), (cx, h)], fill=(119, 129, 150), width=2)
    navy, purple, teal = (20, 43, 74), (139, 124, 246), (42, 157, 143)
    # Letter "F" in the upper-left quadrant (chiral shape: shows reflections and rotations)
    d.rectangle([60, 50, 100, 160], fill=navy)
    d.rectangle([60, 50, 190, 80], fill=navy)
    d.rectangle([60, 95, 160, 120], fill=navy)
    # Purple disc (upper-right), teal triangle (lower-right), arrow along +x
    d.ellipse([360, 50, 440, 130], fill=purple)
    d.polygon([(340, 300), (460, 300), (400, 215)], fill=teal)
    d.polygon([(cx + 10, cy - 8), (cx + 70, cy - 8), (cx + 70, cy - 22), (cx + 100, cy), (cx + 70, cy + 22), (cx + 70, cy + 8), (cx + 10, cy + 8)], fill=(224, 122, 95))
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 255, 255), outline=navy, width=3)
    d.rectangle([0, 0, w - 1, h - 1], outline=navy, width=4)
    return img


def image_corners(w: int, h: int) -> np.ndarray:
    """Corners in the centred, y-up coordinate system (counter-clockwise from bottom-left)."""
    return np.array([[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]])


def transform_image(img: Image.Image, m3: np.ndarray, include_original_frame: bool = False,
                    max_side: int = 6000):
    """Warp `img` with the homogeneous matrix `m3` using inverse mapping.

    The output canvas is the bounding box of the transformed image (so rotations and
    shears are never cropped). For translation the canvas also contains the original
    frame, otherwise the shift would not be visible.
    Returns (PIL image, info dict).
    """
    w, h = img.size
    m3 = np.asarray(m3, dtype=float)
    if abs(np.linalg.det(m3[:2, :2])) < 1e-9:
        raise TransformError("This transformation is singular (determinant 0) and cannot be inverted. Adjust the parameters.")
    corners = image_corners(w, h)
    new = apply_to_points(m3, corners)
    pts = np.vstack([new, corners]) if include_original_frame else new
    xmin, ymin = pts.min(axis=0)
    xmax, ymax = pts.max(axis=0)
    out_w = max(1, int(np.ceil(round(xmax - xmin, 6))))
    out_h = max(1, int(np.ceil(round(ymax - ymin, 6))))
    if out_w > max_side or out_h > max_side:
        raise TransformError(f"The result would be {out_w} × {out_h} px, which is too large. Reduce the parameters.")
    p_out = np.array([[1, 0, xmin], [0, -1, ymax], [0, 0, 1]], dtype=float)   # output pixel -> math coords
    p_in = np.array([[1, 0, w / 2], [0, -1, h / 2], [0, 0, 1]], dtype=float)  # math coords -> input pixel
    a = p_in @ np.linalg.inv(m3) @ p_out                                      # output pixel -> input pixel
    out = img.transform((out_w, out_h), Image.Transform.AFFINE, tuple(a[:2].ravel()),
                        resample=Image.Resampling.BICUBIC, fillcolor=BACKGROUND)
    info = {"corners_before": corners, "corners_after": new, "size_after": (out_w, out_h),
            "bounds": (float(xmin), float(ymin), float(xmax), float(ymax))}
    return out, info
