from typing import TypedDict


class WorkflowState(TypedDict):

    company_description: str
    product_details: str
    target_audience: str
    goals: str
    constraints: str

    research_output: str
    strategy_output: str
    critic_output: str
    planner_output: str

    final_output: str