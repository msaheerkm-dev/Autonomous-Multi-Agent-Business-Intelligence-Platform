from app.services.llm_router import call_llm, route_model


def planner_agent(state):

    prompt = f"""
    Convert into execution plan:

    {state}

    Include:
    - weekly tasks
    - milestones
    """

    return call_llm(prompt, route_model("planner"))