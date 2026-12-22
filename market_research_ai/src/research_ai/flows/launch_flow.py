from pydantic import BaseModel
from market_research_ai.src.research_ai.crews import audit_crew, research_crew, financial_crew, strategy_crew
class LaunchFlowInput(BaseModel):
    """
    Input model for launching a flow.
    """
    flow_name: str
    parameters: dict

    report : 'str'
    report_path : str = ""

class LaunchFlowOutput(BaseModel):
    """
    Output model for launching a flow.
    """
    success: bool
    message: str

    

