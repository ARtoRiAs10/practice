import pytest

from dsa.cli import main


def test_cli_sort(capsys):
    assert main(["sort", "--algo", "merge", "5,2,9,1"]) == 0
    assert capsys.readouterr().out.strip() == "[1, 2, 5, 9]"


def test_cli_search_found_and_missing(capsys):
    assert main(["search", "7", "1,3,5,7,9"]) == 0
    assert "index=3" in capsys.readouterr().out
    assert main(["search", "42", "1,3,5"]) == 1


def test_cli_fib(capsys):
    assert main(["fib", "10"]) == 0
    assert capsys.readouterr().out.strip() == "55"


def test_cli_two_sum_and_failure(capsys):
    assert main(["two-sum", "9", "2,7,11,15"]) == 0
    assert capsys.readouterr().out.strip() == "(0, 1)"
    assert main(["two-sum", "99", "1,2,3"]) == 1


def test_cli_rejects_garbage_numbers(capsys):
    with pytest.raises(SystemExit):
        main(["sort", "1,two,3"])
