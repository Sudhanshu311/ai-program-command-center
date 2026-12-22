import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def test_core_files():
    for p in ['LICENSE','SECURITY.md','CITATION.cff','CODE_OF_CONDUCT.md','CHAPTERS.md','docs/release-process.md','.github/workflows/release-chapter.yml']:
        assert (ROOT/p).is_file()
def test_manifest_and_golden():
    d=json.loads((ROOT/'data/nexus/manifests/sample.json').read_text())
    g=json.loads((ROOT/'golden_results/sample_count_SAMPLE-HEALTHY_sample-v0.1.json').read_text())
    assert d['record_counts']['workstreams']==g['expected_value_or_rubric']==2
def test_no_release_claim():
    assert json.loads((ROOT/'releases/manifests/ch04-example.json').read_text())['status']=='NOT_RELEASED'

def test_phase32_functionality_preserved():
    from app.data import metrics
    assert metrics()=={'workstreams':2,'teams':2,'systems':2,'releases':1}
