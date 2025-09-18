from agents import Agent, ModelSettings, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, function_tool, handoff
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
def add_numbers(num1:int , num2: int):
    sum = num1 + num2
    return f"num1 {num1} and {num2} total {sum}"

@function_tool
def get_weather(city):
    return f"The current weather in {city} is cloudy"

agent = Agent(
    name="assistant",
    tools=[get_weather, add_numbers],
    model=model,
    tool_use_behavior="stop_on_first_tool"
)
result = Runner.run_sync(
    agent,
    "What is the today weather in karachi and what is the answer is 2+2?"
)
print(result.final_output)

