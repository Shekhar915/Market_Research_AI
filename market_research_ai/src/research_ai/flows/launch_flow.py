import sys
from datetime import datetime
from pathlib import Path

from crewai import Crew, Process
from crewai.flow.flow import Flow, listen, start
from pydantic import BaseModel

from market_research_ai.src.research_ai.config.settings import settings
from market_research_ai.src.research_ai.tasks.business_tasks import ALL_TASKS

# CrewAI logs emojis, which the default Windows console encoding cannot print
for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")


class LaunchFlowState(BaseModel):
    """
    State shared between the flow steps.
    """
    business_idea: str = ""
    target_market: str = ""
    report: str = ""
    report_path: str = ""


class LaunchFlow(Flow[LaunchFlowState]):

    def __init__(self, task_callback=None, **kwargs):
        super().__init__(**kwargs)
        self._task_callback = task_callback

    @start()
    def take_business_idea(self):
        self.state.business_idea = self.state.business_idea.strip()
        self.state.target_market = self.state.target_market.strip()
        if not self.state.business_idea or not self.state.target_market:
            raise ValueError("Business idea and target market must be provided.")

    @listen(take_business_idea)
    def generate_report(self):
        crew = Crew(
            agents=[task.agent for task in ALL_TASKS],
            tasks=ALL_TASKS,
            process=Process.sequential,
        ).copy()  # fresh copy so that runs do not share task outputs
        crew.task_callback = self._task_callback

        result = crew.kickoff(inputs={
            "business_idea": self.state.business_idea,
            "target_market": self.state.target_market,
        })
        self.state.report = "\n\n".join(
            f"# {task.name}\n\n{output.raw}" for task, output in zip(ALL_TASKS, result.tasks_output)
        )

    @listen(generate_report)
    def save_report(self):
        reports_dir = Path(settings.reports_dir)
        if not reports_dir.is_absolute():
            reports_dir = settings.PROJECT_DIR / reports_dir
        reports_dir.mkdir(parents=True, exist_ok=True)

        path = reports_dir / f"report_{datetime.now():%Y%m%d_%H%M%S}.md"
        path.write_text(self.state.report, encoding="utf-8")
        self.state.report_path = str(path)
        return self.state.report


def run_launch_flow(business_idea: str, target_market: str, task_callback=None) -> LaunchFlowState:
    flow = LaunchFlow(task_callback=task_callback)
    flow.kickoff(inputs={"business_idea": business_idea, "target_market": target_market})
    return flow.state
