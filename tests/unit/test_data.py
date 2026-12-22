import shutil
from pathlib import Path
import pytest
from app.data import read_entities,metrics,scenario_metrics
DATA=Path(__file__).resolve().parents[2]/'data/nexus/sample'
def copy(tmp_path):
    for p in DATA.glob('*.csv'): shutil.copy(p,tmp_path/p.name)
    return tmp_path
def test_counts(): assert metrics()=={'workstreams':2,'teams':2,'systems':2,'releases':1}
def test_duplicate(tmp_path):
    d=copy(tmp_path);(d/'teams.csv').write_text('team_id,name,workstream_id\nTEAM-01,A,WS-01\nTEAM-01,B,WS-02\n')
    with pytest.raises(ValueError,match='duplicate'): read_entities('teams',d)
def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError): read_entities('systems',tmp_path)
def test_missing_field(tmp_path):
    d=copy(tmp_path);(d/'workstreams.csv').write_text('workstream_id,name\nWS-01,\n')
    with pytest.raises(ValueError,match='missing required name'): read_entities('workstreams',d)
def test_orphan_fk(tmp_path):
    d=copy(tmp_path);(d/'teams.csv').write_text('team_id,name,workstream_id\nTEAM-01,A,WS-99\n')
    with pytest.raises(ValueError,match='orphan'): read_entities('teams',d)
def test_offline(monkeypatch):
    monkeypatch.delenv('NEXUS_API_KEY',raising=False)
    assert scenario_metrics()['counts']['systems']==2
def test_scenario_and_baseline_integrity():
    before=(DATA/'teams.csv').read_bytes()
    assert scenario_metrics('SAMPLE-RISK')['scenario']=='SAMPLE-RISK'
    with pytest.raises(ValueError): scenario_metrics('BAD')
    assert (DATA/'teams.csv').read_bytes()==before
def test_gitignore():
    text=(DATA.parents[2]/'.gitignore').read_text()
    assert '.env' in text and '.venv/' in text
