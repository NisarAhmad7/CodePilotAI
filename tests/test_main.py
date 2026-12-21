
import pytest

import main


def test_main_success(monkeypatch, capsys):
    monkeypatch.setattr(
        "builtins.input",
        lambda _: "Build a todo app"
    )

    mock_agent = lambda prompt, config: {
        "status": "DONE"
    }

    monkeypatch.setattr(main, "agent", type(
        "MockAgent",
        (),
        {"invoke": staticmethod(mock_agent)}
    ))

    monkeypatch.setattr(
        "sys.argv",
        ["main.py"]
    )

    main.main()

    captured = capsys.readouterr()

    assert "DONE" in captured.out


def test_main_keyboard_interrupt(monkeypatch):
    monkeypatch.setattr(
        "builtins.input",
        lambda _: (_ for _ in ()).throw(KeyboardInterrupt())
    )

    monkeypatch.setattr(
        "sys.argv",
        ["main.py"]
    )

    with pytest.raises(SystemExit) as exc:
        main.main()

    assert exc.value.code == 0
