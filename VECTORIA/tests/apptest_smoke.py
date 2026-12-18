import sys; sys.path.insert(0,str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from streamlit.testing.v1 import AppTest
at = AppTest.from_file(str(__import__("pathlib").Path(__file__).resolve().parent.parent/"app.py"), default_timeout=60).run()
assert not at.exception, at.exception
def go(page):
    at.session_state["page"]=page; at.run()
    assert not at.exception, (page, at.exception)
go("Vector Operations and Visualization")
from core import vector_math as vm
for dim in ("2D","3D"):
    at.session_state["vec_dim"]=dim
    for op in vm.OPERATIONS:
        at.session_state["vec_op"]=op; at.run()
        assert not at.exception,(dim,op,at.exception)
        print(dim,op,"errors:",[e.value[:50] for e in at.error])
# zero vector edge
at.session_state["vec_op"]=vm.ANGLE
for i in range(3): at.session_state[f"vec_a{i}"]=0.0
at.run(); print("zero angle:",[e.value for e in at.error], at.exception)
go("Geometric Transformations")
from core import transforms as tf
for k in tf.TRANSFORMATIONS:
    at.session_state["tf_kind"]=k; at.run(); assert not at.exception,(k,at.exception)
    print(k,"ok", [e.value[:40] for e in at.error])
for r in tf.REFLECTIONS:
    at.session_state["tf_kind"]=tf.REFLECTION; at.session_state["tf_refl"]=r; at.run(); assert not at.exception
print("ALL PAGES OK")
