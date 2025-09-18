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

@function_tool(docstring_style="google")
def process_data(data:str)->str:
    """
    process the input data.
    
    Args:
    data:input data to process
    """
    return data

agent = Agent (
    name="main",
    model=model,
    instructions="you are a helpful assistant",
    tools=[process_data]
)
result = Runner.run_sync(
agent,
"what is the weather today in karachi?",
)
print(result.final_output)