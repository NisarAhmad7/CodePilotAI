
from unittest.mock import Mock

import pytest

from agent import graph as graph_module
from agent.states import (
    Plan,
    File,
    TaskPlan,
    ImplementationTask,
    CoderState,
)


def test_planner_agent(monkeypatch):
    plan = Plan(
        name="Todo App",
        description="Todo application",
        techstack="Python",
        features=["Add tasks"],
        files=[File(path="app.py", purpose="Main app")]
    )

    structured_llm = Mock()
    structured_llm.invoke.return_value = plan

    llm_mock = Mock()
    llm_mock.with_structured_output.return_value = structured_llm

    monkeypatch.setattr(graph_module, "llm", llm_mock)

    result = graph_module.planner_agent({
        "user_prompt": "Build a todo app"
    })

    assert result["plan"] == plan


def test_planner_agent_empty_response(monkeypatch):
    structured_llm = Mock()
    structured_llm.invoke.return_value = None

    llm_mock = Mock()
    llm_mock.with_structured_output.return_value = structured_llm

    monkeypatch.setattr(graph_module, "llm", llm_mock)

    with pytest.raises(ValueError):
        graph_module.planner_agent({
            "user_prompt": "Build a todo app"
        })


def test_architect_agent(monkeypatch):
    plan = Plan(
        name="Todo App",
        description="Todo application",
        techstack="Python",
        features=["Add tasks"],
        files=[File(path="app.py", purpose="Main app")]
    )

    task_plan = TaskPlan(
        implementation_steps=[
            ImplementationTask(
                filepath="app.py",
                task_description="Create app"
            )
        ]
    )

    structured_llm = Mock()
    structured_llm.invoke.return_value = task_plan

    llm_mock = Mock()
    llm_mock.with_structured_output.return_value = structured_llm

    monkeypatch.setattr(graph_module, "llm", llm_mock)

    result = graph_module.architect_agent({"plan": plan})

    assert result["task_plan"] == task_plan
    assert result["task_plan"].plan == plan


def test_coder_agent_completed():
    task_plan = TaskPlan(implementation_steps=[])

    coder_state = CoderState(task_plan=task_plan)

    result = graph_module.coder_agent({
        "coder_state": coder_state
    })

    assert result["status"] == "DONE"
