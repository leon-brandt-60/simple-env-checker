from env_checker.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_a50c10():
    raw = [" orbit ", "amber\n", "  ", "bravo"]
    assert process_data(raw) == ["orbit", "amber", "bravo"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
