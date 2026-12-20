import clipy

# to run: uv run pytest tests/test_libs.py
def test_clipy_init():
    center = clipy.init("")
    assert "" == center._name_center