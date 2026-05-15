from app.graph.workflow_graph import build_graph
from app.observability.logger import log_event


def run_orchestration(input_data):

    log_event("Workflow Started")

    graph = build_graph()

    result = graph.invoke(input_data)

    log_event("Workflow Completed")

    return result