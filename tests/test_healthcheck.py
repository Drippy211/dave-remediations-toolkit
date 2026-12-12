import json

import healthcheck


def test_evaluate_below_threshold_is_ok():
    assert healthcheck.evaluate(50, 80) == "OK"


def test_evaluate_at_threshold_is_warn():
    # Boundary case: our rule is "at or above the threshold" = WARN
    assert healthcheck.evaluate(80, 80) == "WARN"


def test_collect_returns_expected_structure():
    results = healthcheck.collect(disk_warn=80, mem_warn=85)
    assert set(results) == {"disk", "memory", "load"}
    assert 0 <= results["disk"]["percent"] <= 100
    assert results["load"]["cores"] >= 1


def test_main_returns_1_when_something_warns():
    # A disk threshold of 0 means any disk usage triggers WARN
    assert healthcheck.main(["--disk-warn", "0"]) == 1


def test_json_output_is_valid(capsys):
    healthcheck.main(["--json"])
    output = capsys.readouterr().out
    data = json.loads(output)  # raises an error if it isn't valid JSON
    assert "disk" in data
def test_main_returns_0_when_all_ok(monkeypatch):
    monkeypatch.setattr(healthcheck.os, "getloadavg", lambda: (0.0, 0.0, 0.0))
    # your two lines go here
