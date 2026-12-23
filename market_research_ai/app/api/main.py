from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from market_research_ai.src.research_ai.flows.launch_flow import run_launch_flow

app = FastAPI(
    title="Market Research AI API",
    description="API for Market Research AI",
)


class ResearchRequest(BaseModel):
    business_idea: str = Field(..., min_length=1, description="The business idea for which market research is to be conducted.")
    target_market: str = Field(..., min_length=1, description="The target market for the business idea.")


@app.post("/research")
def conduct_market_research(request: ResearchRequest):
    """
    Conduct market research based on the provided business idea and target market.
    """
    try:
        state = run_launch_flow(request.business_idea, request.target_market)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return {"report": state.report, "report_path": state.report_path}
