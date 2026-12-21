
import pytest

from agent import tools


@pytest.fixture
def project_root(tmp_path, monkeypatch):
    monkeypatch.setattr(tools, "PROJECT_ROOT", tmp_path)
    return tmp_path


def test_init_project_root(project_root):
    result = tools.init_project_root()

    assert project_root.exists()
    assert result == str(project_root)


def test_write_file(project_root):
    result = tools.write_file.invoke({
        "path": "app.py",
        "content": "print('Hello World')"
    })

    assert (project_root / "app.py").read_text() == "print('Hello World')"
    assert result.startswith("WROTE:")


def test_read_file(project_root):
    (project_root / "app.py").write_text("Hello")

    result = tools.read_file.invoke({"path": "app.py"})

    assert result == "Hello"


def test_read_missing_file(project_root):
    result = tools.read_file.invoke({"path": "missing.py"})

    assert result == ""


def test_list_files(project_root):
    (project_root / "app.py").write_text("Hello")
    (project_root / "utils.py").write_text("World")

    result = tools.list_file.invoke({"directory": "."})

    assert "app.py" in result
    assert "utils.py" in result


def test_list_empty_directory(project_root):
    result = tools.list_file.invoke({"directory": "."})

    assert result == "No files found."


def test_get_current_directory(project_root):
    result = tools.get_current_directory.invoke({})

    assert result == str(project_root)


def test_path_traversal_blocked(project_root):
    with pytest.raises(ValueError):
        tools.safe_path_for_project("../outside.txt")
