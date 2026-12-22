"""Phase 3.2 functional data loader, migrated into Phase 3.3 architecture."""
from pathlib import Path
import pandas as pd
from pydantic import BaseModel, ConfigDict
DATA = Path(__file__).resolve().parents[2] / 'data/nexus/sample'
KEYS = {'workstreams':'workstream_id','teams':'team_id','systems':'system_id','releases':'release_id'}
class Workstream(BaseModel):
    model_config=ConfigDict(extra='forbid')
    workstream_id: str
    name: str

def read_entities(entity, data_dir=DATA):
    if entity not in KEYS: raise ValueError(f'Unknown entity: {entity}')
    path=Path(data_dir)/f'{entity}.csv'
    if not path.exists(): raise FileNotFoundError(f'Required Nexus file not found: {path}')
    df=pd.read_csv(path,dtype=str,keep_default_na=False)
    key=KEYS[entity]
    if df.empty or key not in df or not df[key].str.strip().all(): raise ValueError(f'missing required {key}')
    if df[key].duplicated().any(): raise ValueError(f'duplicate {key}')
    if entity=='workstreams':
        if 'name' not in df or not df['name'].str.strip().all(): raise ValueError('missing required name')
        for row in df.to_dict('records'): Workstream.model_validate(row)
    if entity=='teams':
        if 'workstream_id' not in df or not df['workstream_id'].str.strip().all(): raise ValueError('missing required workstream_id')
        valid=set(read_entities('workstreams',data_dir)['workstream_id'])
        if not set(df['workstream_id']).issubset(valid): raise ValueError('orphan workstream_id')
    return df

def metrics(data_dir=DATA):
    return {entity:len(read_entities(entity,data_dir)) for entity in KEYS}

def scenario_metrics(scenario='SAMPLE-HEALTHY',data_dir=DATA):
    if scenario not in ('SAMPLE-HEALTHY','SAMPLE-RISK'): raise ValueError('Unknown scenario')
    return {'scenario':scenario,'counts':metrics(data_dir)}
