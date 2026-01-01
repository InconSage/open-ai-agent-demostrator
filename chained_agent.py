from dotenv import load_dotenv
from agents import Agent, Runner, agent_tool

load_dotenv()

# ----------------------------
# Specialist agents
# ----------------------------

weather_agent = Agent(
    name="weather_agent",
    instructions=(
        "You are a weather specialist. "
        "Answer only weather-related questions clearly and briefly."
    )
)

tech_agent = Agent(
    name="tech_agent",
    instructions=(
        "You are a software expert. "
        "Answer Python and programming questions clearly."
    )
)

# ----------------------------
# Expose agents as tools
# ----------------------------

@agent_tool
def weather_tool(query: str):
    """
    Handle weather-related queries.

    Args:
        query (str): User's weather question.

    Returns:
        Agent: Weather specialist agent.
    """
    return weather_agent


@agent_tool
def tech_tool(query: str):
    """
    Handle programming and technical queries.

    Args:
        query (str): User's technical question.

    Returns:
        Agent: Technology specialist agent.
    """
    return tech_agent


# ----------------------------
# Orchestrator agent
# ----------------------------

orchestrator = Agent(
    name="orchestrator_agent",
    instructions=(
        "You are an orchestrator agent. "
        "Decide which tool-agent to use based on the user's intent. "
        "Use weather_tool for weather questions and tech_tool for programming questions."
    ),
    tools=[weather_tool, tech_tool]
)

# ----------------------------
# Run
# ----------------------------

result = Runner.run_sync(
    orchestrator,
    "What is the weather in Bangalore today?"
)

print(result)
