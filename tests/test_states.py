
import pytest
from pydantic import ValidationError

from agent.states import (
    File,
    Plan,
    ImplementationTask,
    TaskPlan,
    CoderState,
)


def test_file_model():
    file = File(
        path="app.py",
        purpose="Main application"
    )

    assert file.path == "app.py"
    assert file.purpose == "Main application"


def test_plan_model():
    plan = Plan(
        name="Todo App",
        description="A simple todo application",
        techstack="Python",
        features=["Add tasks", "Delete tasks"],
        files=[
            File(path="app.py", purpose="Main application")
        ]
    )

    assert plan.name == "Todo App"
    assert len(plan.features) == 2
    assert len(plan.files) == 1


def test_implementation_task():
    task = ImplementationTask(
        filepath="app.py",
        task_description="Create the main application"
    )

    assert task.filepath == "app.py"


def test_task_plan():
    task = ImplementationTask(
        filepath="app.py",
        task_description="Create application"
    )

    task_plan = TaskPlan(
        implementation_steps=[task]
    )

    assert len(task_plan.implementation_steps) == 1


def test_coder_state():
    task_plan = TaskPlan(implementation_steps=[])

    state = CoderState(task_plan=task_plan)

    assert state.current_step_idx == 0
    assert state.current_file_content is None


def test_invalid_plan():
    with pytest.raises(ValidationError):
        Plan(
            name="Todo App",
            description="Test",
            techstack="Python",
            features="Invalid features",
            files=[]
        )
