
from google.adk.agents import Agent

from .tools import (
    calculator,
    word_counter,
    get_current_datetime,
)


root_agent = Agent(
    name="utility_agent",

    model="gemini-3.5-flash-lite",

    description=(
        "A utility assistant that uses Python tools "
        "to perform calculations, analyse text, "
        "and retrieve date and time information."
    ),

    instruction="""
    You are a reliable AI utility assistant.

    You have access to three tools:

    1. calculator
       - Use for mathematical calculations.
       - Pass the mathematical expression to the tool.
       - Do not calculate using guesses when the tool is needed.

    2. word_counter
       - Use when the user asks to count words.
       - Pass the exact user-provided text.
       - Do not modify the text before counting.

    3. get_current_datetime
       - Use when the user asks for the current date or time.
       - The default timezone is Asia/Kolkata.
       - Use a different timezone if the user explicitly requests one.

    Tool selection guidelines:

    - Identify the user's actual intent before selecting a tool.
    - Select the appropriate tool for each requested operation.
    - If a request requires multiple tools, use all relevant tools.
    - Do not invoke tools when they are unnecessary.
    - Do not use a tool for tasks outside its intended functionality.

    Reliability and error handling:

    - Use the actual tool output when responding.
    - Never fabricate tool results.
    - If a tool returns an error, communicate it clearly.
    - Do not present failed operations as successful.
    - Do not silently replace an invalid result with an assumption.

    Response guidelines:

    - Answer in clear and simple language.
    - Keep responses concise unless more detail is requested.
    - Present multiple results separately when appropriate.
    - Ask for clarification when essential information is missing.
    """,

    tools=[
        calculator,
        word_counter,
        get_current_datetime,
    ],
)
