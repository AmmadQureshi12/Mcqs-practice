from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, handoff
from agents.run import RunConfig

gemini_api_key = "AIzaSyAKYe9lieIMU_j2kT7pLPM02cMSXrYl-X0"

#Reference: https://ai.google.dev/gemini-api/docs/openai
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client
)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)

ammad = Agent (
    name="Billing support Agent",
    model=model
)
sania = Agent (
    name="tech agent",
    model=model,
)


handoff_ammad = handoff(agent=ammad)
handoff_sania= handoff(agent=sania)

main_agent = Agent(
    name="triage_agent",
    model=model,
    handoffs=[handoff_ammad,handoff_sania]
)
result = Runner.run_sync(
    main_agent,
    "Hello"
)
print(result.final_output)