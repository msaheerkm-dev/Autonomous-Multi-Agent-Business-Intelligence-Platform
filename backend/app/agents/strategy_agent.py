from app.services.llm_router import call_llm, route_model


def strategy_agent(state):

    prompt = f"""
    Create GTM strategy:

    {state}

    Include:
    - pricing
    - growth
    - marketing
    """

    return call_llm(prompt, route_model("strategy"))