"""Run with:  python -m pytest -q"""
import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from core import transforms as tf
from core import vector_math as vm


A3, B3 = np.array([3.0, 2.0, 1.0]), np.array([1.0, 3.0, 2.0])


def test_basic_operations():
    assert np.allclose(vm.add(A3, B3), [4, 5, 3])
    assert np.allclose(vm.subtract(A3, B3), [2, -1, -1])
    assert np.allclose(vm.scalar_multiply(A3, -2), [-6, -4, -2])
    assert vm.dot(A3, B3) == 11
    assert vm.magnitude([3, 4]) == 5


def test_cross_matches_numpy_and_is_perpendicular():
    c = vm.cross(A3, B3)
    assert np.allclose(c, np.cross(A3, B3))
    assert abs(np.dot(c, A3)) < 1e-12 and abs(np.dot(c, B3)) < 1e-12
    with pytest.raises(vm.VectorError):
        vm.cross([1, 2], [3, 4])


def test_angle_and_clamping():
    assert vm.angle_between([1, 0], [0, 1])["degrees"] == pytest.approx(90)
    assert vm.angle_between([1, 1], [2, 2])["degrees"] == pytest.approx(0, abs=1e-6)
    assert vm.angle_between([1, 0], [-3, 0])["degrees"] == pytest.approx(180)
    v = [0.1, 0.2, 0.3]
    assert 0 <= vm.angle_between(v, [x * 3 for x in v])["degrees"] < 1e-3  # rounding stays in range
    with pytest.raises(vm.VectorError):
        vm.angle_between([0, 0], [1, 1])


def test_projection():
    p = vm.projection([3, 4], [1, 0])
    assert np.allclose(p["projection"], [3, 0]) and np.allclose(p["perpendicular"], [0, 4])
    assert abs(np.dot(p["projection"], p["perpendicular"])) < 1e-12
    with pytest.raises(vm.VectorError):
        vm.projection([1, 2], [0, 0])


def test_dimension_mismatch():
    with pytest.raises(vm.VectorError):
        vm.dot([1, 2], [1, 2, 3])


def test_matrices():
    assert np.allclose(tf.rotation_matrix(90), [[0, -1], [1, 0]], atol=1e-12)
    assert np.allclose(tf.rotation_matrix(-90), [[0, 1], [-1, 0]], atol=1e-12)
    assert np.allclose(tf.reflection_matrix("Across the line y = x"), [[0, 1], [1, 0]])
    h, v, comb = tf.shear_matrices(0.5, 0.2)
    assert np.allclose(comb, [[1, 0.5], [0.2, 1.1]])
    assert np.allclose(tf.translation_matrix(5, -3), [[1, 0, 5], [0, 1, -3], [0, 0, 1]])
    assert np.allclose(tf.apply_to_points(tf.translation_matrix(5, -3), [[0, 0]]), [[5, -3]])


def _test_image():
    arr = np.zeros((40, 60, 3), dtype=np.uint8)
    arr[:, :] = (200, 200, 200)
    arr[2:12, 44:58] = (255, 0, 0)  # red block in the upper-right
    return Image.fromarray(arr)


def _red_centroid(img):
    a = np.asarray(img).astype(int)
    mask = (a[:, :, 0] > 200) & (a[:, :, 1] < 80)
    ys, xs = np.nonzero(mask)
    return xs.mean(), ys.mean(), img.size


def test_rotation_90_ccw_moves_upper_right_to_upper_left():
    img = _test_image()
    out, _ = tf.transform_image(img, tf.build_matrix(tf.ROTATION, {"angle": 90}))
    assert out.size == (40, 60)
    x, y, (w, h) = _red_centroid(out)
    assert x < w / 2 and y < h / 2


def test_reflections_match_flips():
    img = _test_image()
    ox = np.asarray(tf.transform_image(img, tf.build_matrix(tf.REFLECTION, {"reflection": "Across the x-axis"}))[0]).astype(int)
    assert np.abs(ox - np.asarray(img.transpose(Image.Transpose.FLIP_TOP_BOTTOM)).astype(int)).max() <= 2
    oy = np.asarray(tf.transform_image(img, tf.build_matrix(tf.REFLECTION, {"reflection": "Across the y-axis"}))[0]).astype(int)
    assert np.abs(oy - np.asarray(img.transpose(Image.Transpose.FLIP_LEFT_RIGHT)).astype(int)).max() <= 2


def test_scaling_sizes():
    out, _ = tf.transform_image(_test_image(), tf.build_matrix(tf.SCALING, {"sx": 2, "sy": 0.5}))
    assert out.size == (120, 20)


def test_translation_direction():
    img = _test_image()
    out, info = tf.transform_image(img, tf.build_matrix(tf.TRANSLATION, {"tx": 30, "ty": 20}), include_original_frame=True)
    assert out.size == (90, 60)
    x, y, _ = _red_centroid(out)
    ox, oy, _ = _red_centroid(img)
    assert x - ox == pytest.approx(0, abs=40) and x > ox   # block ends up further right than where it would be at x offset 0
    assert np.allclose(info["corners_after"] - info["corners_before"], [30, 20])


def test_shear_canvas_and_singular():
    out, _ = tf.transform_image(_test_image(), tf.build_matrix(tf.SHEARING, {"shx": 0.5, "shy": 0}))
    assert out.size == (80, 40)
    with pytest.raises(tf.TransformError):
        tf.transform_image(_test_image(), tf.build_matrix(tf.SCALING, {"sx": 0, "sy": 1}))


def test_invalid_image():
    import io
    with pytest.raises(tf.ImageError):
        tf.prepare_image(io.BytesIO(b"not an image"))


def test_pdf_report_and_names():
    from ui import report
    assert report.pdf_filename(vm.ADD) == "Vector_Addition_Calculation_and_Graph.pdf"
    for op in vm.OPERATIONS:
        a, b = ([3, 2, 1], [1, 3, 2])
        assert report.build_pdf(op, a, b, 2)[:4] == b"%PDF"
