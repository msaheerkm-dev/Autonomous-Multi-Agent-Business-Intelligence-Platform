from app.services.llm_router import call_llm, route_model


def research_agent(state):

    prompt = f"""
    Analyze market for:

    {state}

    Output:
    - competitors
    - trends
    - audience insights
    """

    return call_llm(prompt, route_model("research"))