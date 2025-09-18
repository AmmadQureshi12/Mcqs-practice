from agents import Agent, MaxTurnsExceeded, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, function_tool, handoff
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
@function_tool
def get_weather(city:str):
    return f"The current weather is {city} is cloudy"

main_agent= Agent(
    name="Assistant",
    instructions="you are a python assistant ",
    model=model,
    tools=[get_weather]
)
try:
    result = Runner.run_sync(main_agent, "What is current weather in karachi1", max_turns=2)
    print(result.final_output)
except MaxTurnsExceeded as e:
    print("Too many turns")