from agents import Agent, FileSearchTool, MaxTurnsExceeded, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, function_tool, handoff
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
def failure_function(ctx, excpt):
    return"At this movement API is not working please try again"
@function_tool(failure_error_function=failure_function)
def get_weather()->str:
    """This Docstring will be ignored"""
    raise ValueError("Error occurrred")

agent = Agent(
    name="Ammad",
    instructions="you are a helpfulassistant",
    model=model,
    tools=[get_weather]
)
result = Runner.run_sync(
    agent,
    "what is weather today in karachi",
)
print(result.final_output)