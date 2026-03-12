from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions related to chemical compound.',
    instruction='Answer user questions to the best of your knowledge only related to chemical and chemical compound',
)
