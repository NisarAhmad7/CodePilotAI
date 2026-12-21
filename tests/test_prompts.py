
from agent.prompts import (
    planner_prompt,
    architect_prompt,
    coder_system_prompt,
)


def test_planner_prompt():
    prompt = planner_prompt("Build a todo application")

    assert "Build a todo application" in prompt
    assert "PLANNER agent" in prompt


def test_architect_prompt():
    prompt = architect_prompt("Todo application plan")

    assert "Todo application plan" in prompt
    assert "ARCHITECT agent" in prompt
    assert "IMPLEMENTATION TASKS" in prompt


def test_coder_system_prompt():
    prompt = coder_system_prompt()

    assert "CODER agent" in prompt
    assert "read_file" in prompt
    assert "write_file" in prompt
