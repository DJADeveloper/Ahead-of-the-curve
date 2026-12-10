from src.main import build_prompt


def test_prompt_includes_task():
    assert "plat" in build_prompt("check this plat")
