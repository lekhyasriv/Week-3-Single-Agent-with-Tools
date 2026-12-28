# Single Agent with Tools

A tool-using AI agent built with Python, Google Agent Development Kit (ADK), and Gemini.

The agent interprets user requests and selects appropriate Python tools to perform calculations, count words, and retrieve date and time information.

## Features

- **Calculator:** Evaluates mathematical expressions using a restricted Python AST-based evaluator.
- **Word Counter:** Counts whitespace-separated words in user-provided text.
- **Date and Time:** Retrieves the current date and time using a specified timezone.
- **Tool Selection:** Uses the agent's instructions to identify and invoke the appropriate tool.
- **Error Handling:** Validates inputs and handles invalid expressions, unsupported operations, and invalid timezones.
- **Integration Testing:** Tests actual agent interactions with the Gemini API.

## Tech Stack

- Python 3.12
- Google Agent Development Kit (ADK)
- Gemini
- Pytest
- Python `ast`, `datetime`, and `zoneinfo` modules

## Project Structure

```text
Week-3-Single-Agent-with-Tools/
│
├── agent/
│   ├── __init__.py
│   ├── agent.py
│   └── tools.py
│
├── tests/
│   ├── test_agent.py
│   ├── test_tools.py
│   └── test_agent_integration.py
│
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

**Note:** The `.env` file is created locally and is intentionally excluded from version control.

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/lekhyasriv/Week-3-Single-Agent-with-Tools.git
cd Week-3-Single-Agent-with-Tools
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate the virtual environment:

**macOS / Linux**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_api_key
GOOGLE_GENAI_USE_VERTEXAI=FALSE
```

Replace `your_api_key` with your Gemini API key.

**Important:** Keep the `.env` file private. It is excluded from Git using `.gitignore`.

## Running the Agent

Start the Google ADK development interface:

```bash
adk web .
```

Open the local URL displayed in the terminal to interact with the agent.

## Available Tools

| Tool | Description |
|---|---|
| `calculator` | Evaluates basic mathematical expressions. |
| `word_counter` | Counts words in provided text. |
| `get_current_datetime` | Retrieves date and time for a given timezone. |

### Example Interactions

**Calculator**

```text
User: Calculate 458 * 29
Agent: The result is 13,282.
```

**Word Counter**

```text
User: Count the words in "Hello world from Python"
Agent: The text contains 4 words.
```

**Date and Time**

```text
User: What is the current date and time in Tokyo?
Agent: Returns the current date and time in the Asia/Tokyo timezone.
```

## Testing

Run all tests:

```bash
python -m pytest -v
```

Run unit and configuration tests only:

```bash
python -m pytest -v -m "not integration"
```

Run integration tests:

```bash
python -m pytest -v -m integration
```

Integration tests require a valid Gemini API key and an internet connection.

### Test Results

- Unit and configuration tests: 36 passed
- Integration tests: 3 passed
- **Total: 39 passed**

## Security and Validation

- Mathematical expressions are evaluated using Python's AST module instead of `eval()`.
- Only explicitly supported mathematical operators are permitted.
- Expression length, AST complexity, and numeric values are restricted.
- Input types and text length are validated.
- Invalid timezone identifiers are handled without crashing the tool.

## Project Goal

The goal of this project is to build a single AI agent capable of selecting and invoking Python tools based on user intent, while maintaining reliable tool execution, input validation, and test coverage.
