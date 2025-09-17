from ai_agent import get_response_from_ai_agent

resp = get_response_from_ai_agent(
    llm_id="gpt-4o-mini",
    query=["Hello!"],
    allow_search=False,
    system_prompt="You are a friendly assistant",
    provider="OpenAI"
)
print(resp)
