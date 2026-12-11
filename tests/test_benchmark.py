import csv

import pytest

from algorithms.benchmark import measure, run_benchmark, save_benchmark


def test_measure_independent_inputs():
    original = [3, 1, 2]
    received = []

    def fake_sort(items):
        assert items == [3, 1, 2]
        received.append(items)
        items.clear()

    elapsed = measure(fake_sort, original)
    assert len(received) == 5
    assert len({id(items) for items in received}) == 5
    assert original == [3, 1, 2]
    assert elapsed >= 0


def test_measure_mean(monkeypatch):
    ticks = iter([0, 1, 2, 4, 5, 8, 9, 13, 14, 19])
    monkeypatch.setattr("algorithms.benchmark.perf_counter", lambda: next(ticks))
    assert measure(lambda items: items, [1]) == pytest.approx(3.0)


def test_run_benchmark(monkeypatch):
    # Avoid actually running quadratic sorts on 10,000 elements.
    generated = []
    measured = []

    def fake_generator(size, seed=None):
        result = [size]
        generated.append(result)
        return result

    def fake_measure(sort_func, items, repeats=5):
        measured.append((sort_func, items, repeats))
        return 0.125

    for name in ("generate_random", "generate_sorted", "generate_reversed",
                 "generate_nearly_sorted", "generate_duplicates"):
        monkeypatch.setattr(f"algorithms.benchmark.{name}", fake_generator)
    monkeypatch.setattr("algorithms.benchmark.measure", fake_measure)

    rows = run_benchmark()
    assert len(generated) == 15
    assert len(measured) == len(rows) == 30
    assert len({(r["algorithm"], r["dataset"], r["size"]) for r in rows}) == 30
    assert {r["size"] for r in rows} == {100, 1000, 10000}
    assert {r["algorithm"] for r in rows} == {"insertion_sort", "merge_sort"}
    assert {r["dataset"] for r in rows} == {
        "random", "sorted", "reversed", "nearly_sorted", "duplicates"
    }
    assert all(r["repeats"] >= 5 and r["mean_time"] == 0.125 for r in rows)
    assert all(call[2] >= 5 for call in measured)
    for items in generated:
        calls = [call for call in measured if call[1] is items]
        assert len(calls) == 2
        assert calls[0][0] is not calls[1][0]


def test_save_benchmark(tmp_path):
    path = tmp_path / "benchmark.csv"
    rows = [{"algorithm": "merge_sort", "dataset": "random", "size": 100,
             "repeats": 5, "mean_time": 0.125}]
    save_benchmark(rows, str(path))

    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == ["algorithm", "dataset", "size", "repeats", "mean_time"]
        assert list(reader) == [{key: str(value) for key, value in rows[0].items()}]
