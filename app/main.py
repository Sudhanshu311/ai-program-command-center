"""Offline Phase 3.2 vertical slice preserved under Phase 3.3 structure."""
import streamlit as st
import plotly.express as px
from app.data import read_entities, scenario_metrics
st.set_page_config(page_title='Nexus Program Command Center',layout='wide')
st.title('Nexus e-Commerce Platform')
st.caption('Illustrative sample-v0.2, NOT the full 8/12/15/3 Nexus baseline')
scenario=st.selectbox('Scenario',['SAMPLE-HEALTHY','SAMPLE-RISK'])
try:
    result=scenario_metrics(scenario)
    st.info(f"Offline | {result['scenario']}")
    for col,(name,count) in zip(st.columns(4),result['counts'].items()): col.metric(name.title(),count)
    df=read_entities('teams').groupby('workstream_id',as_index=False).size()
    st.plotly_chart(px.bar(df,x='workstream_id',y='size',title='Teams by workstream'),use_container_width=True)
    st.success('Primary and team FK checks passed')
except (ValueError,FileNotFoundError) as exc: st.error(str(exc))
