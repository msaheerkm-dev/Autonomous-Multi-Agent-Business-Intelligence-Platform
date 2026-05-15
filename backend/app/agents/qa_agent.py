from app.services.llm_router import call_llm, route_model


def qa_agent(state):

    prompt = f"""
    Validate completeness:

    {state}
    """

    return call_llm(prompt, route_model("qa"))