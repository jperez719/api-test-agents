from pathlib import Path

from triage.prompt import build_prompt


def test_prompt_keeps_deepest_caused_by_line():
    log = Path("samples/unknown-host.log").read_text()
    prompt = build_prompt(log, "")
    assert "Caused by: java.net.UnknownHostException: postgres" in prompt


def test_prompt_tells_model_to_focus_on_deepest_cause():
    prompt = build_prompt("any trace", "")
    assert 'deepest "Caused by:" line' in prompt