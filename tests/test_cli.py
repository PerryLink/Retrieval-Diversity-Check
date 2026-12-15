import json
import sys

from retrieval_diversity_check.cli import main


def run_main(monkeypatch, args):
    monkeypatch.setattr(sys, "argv", ["retrieval-diversity-check", *args])
    return main()


def test_output_file_and_metrics(tmp_path, monkeypatch):
    input_file = tmp_path / "input.txt"
    input_file.write_text("alpha\nbeta\nalpha\nbeta\n", encoding="utf-8")
    output_file = tmp_path / "result.json"

    rc = run_main(
        monkeypatch,
        ["-i", str(input_file), "-o", str(output_file)],
    )

    assert rc == 0
    data = json.loads(output_file.read_text(encoding="utf-8"))
    assert data["total_texts"] == 4
    assert data["unique_count"] == 2
    assert data["duplicate_count"] == 2
    assert data["token_savings"] == 50.0
    assert data["duplicates"] == [
        {"i": 0, "j": 2, "similarity": 1.0},
        {"i": 1, "j": 3, "similarity": 1.0},
    ]


def test_no_entropy_claim_when_no_duplicates(tmp_path, monkeypatch, capsys):
    input_file = tmp_path / "input.txt"
    input_file.write_text("alpha\nbeta\ngamma\n", encoding="utf-8")

    rc = run_main(monkeypatch, ["-i", str(input_file)])

    captured = capsys.readouterr()
    assert rc == 0
    assert "未检测到重复内容" in captured.out
    assert "信息熵" not in captured.out


def test_cjk_ngram_options_affect_detection(tmp_path, monkeypatch):
    input_file = tmp_path / "input.txt"
    input_file.write_text("今天天气很好\n今天天气非常好\n", encoding="utf-8")
    output_file = tmp_path / "result.json"

    rc = run_main(
        monkeypatch,
        [
            "-i", str(input_file),
            "-t", "0.2",
            "--cjk-ngram-min", "2",
            "--cjk-ngram-max", "4",
            "-o", str(output_file),
        ],
    )

    assert rc == 0
    data = json.loads(output_file.read_text(encoding="utf-8"))
    assert data["cjk_ngram_range"] == [2, 4]
    assert data["duplicate_count"] == 1


def test_invalid_cjk_ngram_options(tmp_path, monkeypatch):
    input_file = tmp_path / "input.txt"
    input_file.write_text("alpha\nbeta\n", encoding="utf-8")

    rc = run_main(
        monkeypatch,
        ["-i", str(input_file), "--cjk-ngram-min", "0"],
    )

    assert rc == 1
