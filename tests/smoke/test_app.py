from pathlib import Path
from streamlit.testing.v1 import AppTest
def test_streamlit_smoke():
    path=Path(__file__).resolve().parents[2]/'app/main.py'
    at=AppTest.from_file(str(path)).run(timeout=20)
    assert not at.exception
    assert len(at.metric)==4
