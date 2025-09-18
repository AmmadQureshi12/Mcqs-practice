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
def translate(text:str, target_lang: str):
    return f"Translating `{text}` to {target_lang}..."

translation_agent = Agent(
    name="Translate",
    model=model,
    instructions="Translate to spanish",
    tools=[translate]
)
@function_tool(use_docstring_info=True)
def my_fuction(data:str) :
    """Return the current Weather for a given city."""
    return f"{data} weather is sunny"

agent = Agent(
    name="Main",
    instructions="you are a helful assistant",
    model=model,
    tools=[my_fuction]
)
result =Runner.run_sync(
    agent,
    "What is the today weather in karachi?"
)
print(result.final_output)