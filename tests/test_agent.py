
from agent.agent import root_agent
from agent.tools import (
    calculator,
    word_counter,
    get_current_datetime,
)


def test_agent_name():
    assert root_agent.name == "utility_agent"


def test_agent_has_three_tools():
    assert len(root_agent.tools) == 3


def test_agent_tool_registration():
    tool_names = [tool.__name__ for tool in root_agent.tools]

    assert "calculator" in tool_names
    assert "word_counter" in tool_names
    assert "get_current_datetime" in tool_names


def test_agent_registers_correct_tool_functions():
    registered_tools = set(root_agent.tools)

    assert calculator in registered_tools
    assert word_counter in registered_tools
    assert get_current_datetime in registered_tools


def test_agent_has_model_configured():
    assert root_agent.model is not None


def test_agent_has_description():
    assert root_agent.description
    assert isinstance(root_agent.description, str)


def test_agent_has_instructions():
    assert root_agent.instruction
    assert isinstance(root_agent.instruction, str)


def test_agent_instruction_mentions_all_tools():
    instruction = root_agent.instruction

    assert "calculator" in instruction
    assert "word_counter" in instruction
    assert "get_current_datetime" in instruction
