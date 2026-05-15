from langgraph.graph import StateGraph
from app.graph.workflow_state import WorkflowState

from app.agents.research_agent import research_agent
from app.agents.strategy_agent import strategy_agent
from app.agents.critic_agent import critic_agent
from app.agents.planner_agent import planner_agent
from app.agents.qa_agent import qa_agent


def build_graph():

    graph = StateGraph(WorkflowState)

    graph.add_node("research", research_agent)
    graph.add_node("strategy", strategy_agent)
    graph.add_node("critic", critic_agent)
    graph.add_node("planner", planner_agent)
    graph.add_node("qa", qa_agent)

    graph.set_entry_point("research")

    graph.add_edge("research", "strategy")
    graph.add_edge("strategy", "critic")
    graph.add_edge("critic", "planner")
    graph.add_edge("planner", "qa")

    return graph.compile()