
from agent.tools import calculator, word_counter, get_current_datetime


def test_calculator():
    assert calculator("10 + 20") == "30"
    assert calculator("100 / 4") == "25.0"
    assert calculator("10 / 0") == "Unable to calculate the expression."


def test_calculator_invalid_input():
    assert calculator("hello") == "Invalid mathematical expression."


def test_word_counter():
    assert word_counter(
        "Hello world from Python") == "The text contains 4 words."


def test_word_counter_empty():
    assert word_counter("") == "The text contains 0 words."


def test_datetime():
    result = get_current_datetime()

    assert isinstance(result, str)
    assert len(result) > 10


def test_invalid_timezone():
    assert get_current_datetime(
        "Invalid/Timezone") == "Invalid timezone: Invalid/Timezone"


def test_calculator_nested_expression():
    assert calculator("2 + (3 * 4)") == "14"


def test_calculator_rejects_unsupported_operator():
    assert calculator("2 ** 3") == "Unable to calculate the expression."


def test_calculator_rejects_code_execution():
    expression = "__import__('os').system('echo hacked')"
    assert calculator(expression) == "Invalid mathematical expression."


def test_calculator_empty_input():
    assert calculator("") == "Invalid mathematical expression."


def test_calculator_rejects_non_string():
    assert calculator(123) == "Invalid mathematical expression."


def test_calculator_rejects_large_expression():
    expression = "1" * 101
    assert calculator(expression) == "Invalid mathematical expression."


def test_calculator_rejects_excessive_complexity():
    expression = "+".join(["1"] * 50)
    assert calculator(expression) == "Invalid mathematical expression."


def test_calculator_rejects_large_result():
    expression = "9" * 51
    assert calculator(expression) == "Unable to calculate the expression."


def test_word_counter_rejects_non_string():
    assert word_counter(123) == "Invalid input: text must be a string."


def test_word_counter_rejects_large_text():
    text = "a" * 100001
    assert word_counter(text) == "Input text is too long."


def test_datetime_rejects_non_string_timezone():
    assert get_current_datetime(
        123) == "Invalid timezone: timezone must be a string."


def test_datetime_rejects_empty_timezone():
    assert get_current_datetime("") == "Invalid timezone."

# Additional calculator edge cases


def test_calculator_whitespace_input():
    assert calculator("   ") == "Invalid mathematical expression."


def test_calculator_negative_numbers():
    assert calculator("-10 + 5") == "-5"


def test_calculator_decimal_numbers():
    assert calculator("2.5 * 4") == "10.0"


def test_calculator_modulo():
    assert calculator("17 % 5") == "2"


# Additional word counter edge cases

def test_word_counter_whitespace_only():
    assert word_counter("     ") == "The text contains 0 words."


def test_word_counter_newlines():
    assert word_counter("Hello\nworld\nPython") == "The text contains 3 words."


def test_word_counter_unicode():
    assert word_counter("Hello नमस्ते 世界") == "The text contains 3 words."


# Additional datetime edge cases

def test_datetime_timezone_with_whitespace():
    result = get_current_datetime(" Asia/Tokyo ")

    assert "JST" in result


def test_calculator_rejects_non_finite_result():
    assert calculator("1e309") == "Invalid mathematical expression."


def test_calculator_rejects_unsupported_function():
    assert calculator("abs(-5)") == "Invalid mathematical expression."
