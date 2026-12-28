
import os
import pytest
from dotenv import load_dotenv
from google.adk.runners import InMemoryRunner

from agent.agent import root_agent


load_dotenv(".env")

pytestmark = pytest.mark.integration


@pytest.fixture
def runner():
    return InMemoryRunner(agent=root_agent)


@pytest.mark.asyncio
async def test_calculator_tool_integration(runner):
    events = await runner.run_debug(
        "Calculate 458 * 29",
        verbose=False
    )

    calls = [
        part.function_call
        for event in events
        if event.content
        for part in event.content.parts
        if part.function_call
    ]

    responses = [
        part.function_response
        for event in events
        if event.content
        for part in event.content.parts
        if part.function_response
    ]

    assert any(call.name == "calculator" for call in calls)
    assert any(
        response.name == "calculator"
        and response.response.get("result") == "13282"
        for response in responses
    )


@pytest.mark.asyncio
async def test_word_counter_tool_integration(runner):
    events = await runner.run_debug(
        "Count the words in this exact sentence: "
        "I am building my third RAG internship project.",
        verbose=False
    )

    calls = [
        part.function_call
        for event in events
        if event.content
        for part in event.content.parts
        if part.function_call
    ]

    responses = [
        part.function_response
        for event in events
        if event.content
        for part in event.content.parts
        if part.function_response
    ]

    assert any(call.name == "word_counter" for call in calls)
    assert any(
        response.name == "word_counter"
        and response.response.get("result") == "The text contains 8 words."
        for response in responses
    )


@pytest.mark.asyncio
async def test_datetime_tool_integration(runner):
    events = await runner.run_debug(
        "What is the current date and time in Tokyo?",
        verbose=False
    )

    calls = [
        part.function_call
        for event in events
        if event.content
        for part in event.content.parts
        if part.function_call
    ]

    responses = [
        part.function_response
        for event in events
        if event.content
        for part in event.content.parts
        if part.function_response
    ]

    assert any(
        call.name == "get_current_datetime"
        and call.args.get("timezone") == "Asia/Tokyo"
        for call in calls
    )

    assert any(
        response.name == "get_current_datetime"
        and "JST" in response.response.get("result", "")
        for response in responses
    )
