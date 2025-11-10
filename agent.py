"""
Simple Google ADK Agent with 4 Tools using Ollama Gemma

This agent has 4 tools:
1. Time - Get current time
2. Weather - Get weather info (free API)
3. Currency - Get exchange rates (free API)
4. Joke - Get random jokes (free API)

Prerequisites:
1. Install Ollama: https://ollama.ai/
2. Pull Gemma model: ollama pull gemma:2b
3. Install dependencies: pip install google-adk requests

Usage:
    adk web

    OR run programmatically:
    python LocalAgent/agent.py
"""

from datetime import datetime
import requests
import asyncio
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types


# Tool 1: Get Current Time
def get_current_time() -> dict:
    """Get the current date and time.

    Returns:
        dict: Current time information with status and message
    """
    now = datetime.now()
    time_str = now.strftime("%Y-%m-%d %H:%M:%S")
    day_str = now.strftime("%A")

    return {
        "status": "success",
        "time": time_str,
        "day": day_str,
        "message": f"Current time is {time_str} ({day_str})"
    }


# Tool 2: Get Weather Information
def get_weather(city: str = "London") -> dict:
    """Get current weather for a city using free wttr.in API.

    Args:
        city: Name of the city (default: London)

    Returns:
        dict: Weather information with status and data
    """
    try:
        # Using wttr.in free API - no key required
        url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            data = response.json()
            current = data['current_condition'][0]

            return {
                "status": "success",
                "city": city,
                "temperature": f"{current['temp_C']}°C",
                "condition": current['weatherDesc'][0]['value'],
                "humidity": f"{current['humidity']}%",
                "message": f"Weather in {city}: {current['temp_C']}°C, {current['weatherDesc'][0]['value']}"
            }
        else:
            return {
                "status": "error",
                "message": f"Could not fetch weather for {city}"
            }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Error getting weather: {str(e)}"
        }


# Tool 3: Get Currency Exchange Rate
def get_exchange_rate(from_currency: str = "USD", to_currency: str = "EUR") -> dict:
    """Get exchange rate between two currencies using free API.

    Args:
        from_currency: Source currency code (default: USD)
        to_currency: Target currency code (default: EUR)

    Returns:
        dict: Exchange rate information
    """
    try:
        # Using exchangerate-api.com free tier - no key required
        url = f"https://api.exchangerate-api.com/v4/latest/{from_currency.upper()}"
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            data = response.json()
            to_curr = to_currency.upper()

            if to_curr in data['rates']:
                rate = data['rates'][to_curr]
                return {
                    "status": "success",
                    "from": from_currency.upper(),
                    "to": to_curr,
                    "rate": rate,
                    "message": f"1 {from_currency.upper()} = {rate} {to_curr}"
                }
            else:
                return {
                    "status": "error",
                    "message": f"Currency {to_curr} not found"
                }
        else:
            return {
                "status": "error",
                "message": "Could not fetch exchange rates"
            }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Error getting exchange rate: {str(e)}"
        }


# Tool 4: Get Random Joke
def get_joke(category: str = "any") -> dict:
    """Get a random joke using free JokeAPI.

    Args:
        category: Joke category - any, programming, misc, dark, pun, spooky, christmas (default: any)

    Returns:
        dict: Joke information
    """
    try:
        # Using JokeAPI - free, no key required
        url = f"https://v2.jokeapi.dev/joke/{category}?safe-mode"
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            data = response.json()

            if data['type'] == 'single':
                joke_text = data['joke']
            else:
                joke_text = f"{data['setup']} - {data['delivery']}"

            return {
                "status": "success",
                "category": data['category'],
                "joke": joke_text,
                "message": joke_text
            }
        else:
            return {
                "status": "error",
                "message": "Could not fetch joke"
            }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Error getting joke: {str(e)}"
        }


# Create the agent with Ollama Gemma model
root_agent = Agent(
    name='InfoAgent',
    model=LiteLlm(model='ollama_chat/gemma3-tool:latest'),
    description='A helpful assistant with time, weather, currency, and joke tools',
    instruction="""
You are a helpful assistant with access to 4 tools:

1. get_current_time - Get the current date and time
2. get_weather - Get weather information for any city
3. get_exchange_rate - Get currency exchange rates between any two currencies
4. get_joke - Get random jokes (categories: any, programming, misc, pun)

IMPORTANT RULES:

1. MULTIPLE TOOLS: You can use multiple tools in a single response when needed!
   - If user asks for multiple things, use multiple tools
   - Example: "time and weather" -> use BOTH tools

2. NEVER SHOW RAW JSON: Always format tool results in natural language!
   - BAD: {"status": "success", "time": "16:33:45"}
   - GOOD: "The current time is 16:33:45"

3. READ THE TOOL RESULTS: Extract the information from the tool response
   - Look for fields like "message", "time", "temperature", "rate", "joke"
   - Present the information in a friendly, conversational way

4. BE CONVERSATIONAL:
   - Use complete sentences
   - Be friendly and helpful
   - Explain the results clearly

Examples:
- User: "What time is it?"
  Tool returns: {"status": "success", "time": "16:33:45", "day": "Saturday"}
  You say: "The current time is 16:33:45 on Saturday"

- User: "Weather in Paris?"
  Tool returns: {"status": "success", "temperature": "12°C", "condition": "Cloudy"}
  You say: "The weather in Paris is 12°C and cloudy"

- User: "Convert USD to EUR"
  Tool returns: {"status": "success", "rate": 0.92}
  You say: "The exchange rate is 1 USD = 0.92 EUR"

Always be helpful and conversational!
""",
    tools=[get_current_time, get_weather, get_exchange_rate, get_joke]
)


# --- Main Execution Function ---
# This function runs the agent using the official ADK pattern

# --- PRODUCTION VERSION: Get Final Response Only ---
async def get_response(user_query: str, app_name: str = "InfoAgent", user_id: str = "user_1"):
    """
    Production-ready function that returns only the final response.
    No debug output, no pipeline details - just the answer.

    Args:
        user_query: The user's question or request
        app_name: Application name for session management
        user_id: User identifier for session management

    Returns:
        str: The final response from the agent
    """
    # Create session service and runner
    session_service = InMemorySessionService()
    runner = Runner(
        agent=root_agent,
        app_name=app_name,
        session_service=session_service
    )

    # Create a new session
    session = await session_service.create_session(
        app_name=app_name,
        user_id=user_id
    )

    # Create user message
    user_message = types.Content(
        role='user',
        parts=[types.Part(text=user_query)]
    )

    # Run the agent and extract final response
    final_response_text = ""

    async for event in runner.run_async(
        user_id=user_id,
        session_id=session.id,
        new_message=user_message
    ):
        if event.is_final_response():
            if event.content and event.content.parts:
                final_response_text = event.content.parts[0].text

    return final_response_text


# --- DEVELOPMENT VERSION: Full Pipeline with Debug Output ---
async def run_agent_async(user_query: str, app_name: str = "InfoAgent", user_id: str = "user_1"):
    """
    Development version with full pipeline visibility and debug output.
    Use this for testing and debugging.

    Args:
        user_query: The user's question or request
        app_name: Application name for session management
        user_id: User identifier for session management

    Returns:
        str: The final response from the agent
    """
    print("\n" + "="*80)
    print("GOOGLE ADK AGENT - LOCAL EXECUTION")
    print("="*80)
    print(f"\nUser Query: {user_query}")
    print(f"App Name: {app_name}")
    print(f"User ID: {user_id}")
    print("\n" + "-"*80)

    # Create session service and runner
    session_service = InMemorySessionService()
    runner = Runner(
        agent=root_agent,
        app_name=app_name,
        session_service=session_service
    )

    # Create a new session for this run
    session = await session_service.create_session(
        app_name=app_name,
        user_id=user_id
    )

    print(f"\n[Session Created: {session.id}]")

    # Create user message
    user_message = types.Content(
        role='user',
        parts=[types.Part(text=user_query)]
    )

    # Run the agent pipeline using the official ADK pattern
    final_response_text = ""

    print("\n[Starting Agent Pipeline]\n")

    async for event in runner.run_async(
        user_id=user_id,
        session_id=session.id,
        new_message=user_message
    ):
        # Print event information for debugging
        if event.author:
            print(f"[Event from: {event.author}]")

        # Print tool calls if any
        if event.content and event.content.parts:
            for part in event.content.parts:
                if hasattr(part, 'function_call') and part.function_call:
                    print(f"  🔧 Tool Call: {part.function_call.name}")
                elif hasattr(part, 'function_response') and part.function_response:
                    print(f"  ✅ Tool Result: {part.function_response.name}")

        # Check if this is the final response
        if event.is_final_response():
            if event.content and event.content.parts:
                final_response_text = event.content.parts[0].text
                print(f"\n[Final Response]:")
                print(f"{final_response_text}")

    print("\n" + "="*80)
    print("EXECUTION COMPLETE")
    print("="*80)

    return final_response_text


# --- Synchronous Wrappers ---
def get_final_response(user_query: str, app_name: str = "InfoAgent", user_id: str = "user_1"):
    """
    PRODUCTION: Get only the final response - no debug output.
    Use this in production environments.

    Args:
        user_query: The user's question or request
        app_name: Application name for session management
        user_id: User identifier for session management

    Returns:
        str: The final response from the agent
    """
    return asyncio.run(get_response(user_query, app_name, user_id))


def run_agent(user_query: str, app_name: str = "InfoAgent", user_id: str = "user_1"):
    """
    DEVELOPMENT: Run agent with full pipeline visibility.
    Use this for testing and debugging.

    Args:
        user_query: The user's question or request
        app_name: Application name for session management
        user_id: User identifier for session management

    Returns:
        str: The final response from the agent
    """
    return asyncio.run(run_agent_async(user_query, app_name, user_id))


# --- Main Execution ---
if __name__ == "__main__":
    query = input("\n💬 You: ")

    # PRODUCTION MODE: Only final response
    print("\n🤖 Agent is thinking...\n")
    response = get_final_response(query)
    print(f"✅ {response}")

    # DEVELOPMENT MODE: Uncomment below to see full pipeline
    # response = run_agent(query)
