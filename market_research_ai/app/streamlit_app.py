import sys
import threading
from pathlib import Path

import streamlit as st
from streamlit.runtime.scriptrunner import add_script_run_ctx, get_script_run_ctx

# make the repository root importable when started with `streamlit run`
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

st.set_page_config(page_title="Market Research AI", layout="wide")
st.title("Market Research AI")
st.caption("Market research, financials, marketing strategy and audit for your business idea.")

with st.form("research"):
    business_idea = st.text_area("Business idea", placeholder="A subscription box of healthy snacks for offices")
    target_market = st.text_input("Target market", placeholder="Mid-sized companies in Bengaluru")
    submitted = st.form_submit_button("Generate report", type="primary")

if submitted:
    st.session_state.pop("result", None)
    if not business_idea.strip() or not target_market.strip():
        st.warning("Please enter both a business idea and a target market.")
    else:
        try:
            from market_research_ai.src.research_ai.flows.launch_flow import run_launch_flow

            ctx = get_script_run_ctx()
            with st.status("Agents are working. This can take a few minutes.", expanded=True) as status:
                def on_task_done(output):
                    # CrewAI calls this from a worker thread
                    add_script_run_ctx(threading.current_thread(), ctx)
                    status.write(f"Done: {output.name}")

                st.session_state["result"] = run_launch_flow(business_idea, target_market, on_task_done)
                status.update(label="Report ready", state="complete", expanded=False)
        except Exception as e:
            st.error(f"Research failed: {e}")

result = st.session_state.get("result")
if result:
    st.download_button("Download report", result.report, file_name=Path(result.report_path).name,
                       mime="text/markdown")
    st.markdown(result.report.replace("$", r"\$"))
