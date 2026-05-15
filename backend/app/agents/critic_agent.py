from app.services.llm_router import call_llm, route_model


def critic_agent(state):

    prompt = f"""
    Critically analyze:

    {state}

    Find:
    - flaws
    - missing logic
    - hallucinations
    """

    return call_llm(prompt, route_model("critique"))