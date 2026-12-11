import csv
from time import perf_counter

from .generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)
from .sorting import insertion_sort, merge_sort


def measure(sort_func, items: list, repeats: int = 5) -> float:
    if type(repeats) is not int:
        raise TypeError("Количество повторов должно быть целым числом")

    if repeats < 5:
        raise ValueError("Необходимо не менее пяти повторов")

    results = []
    for _ in range(repeats):
        test_items = items.copy()

        start = perf_counter()

        sort_func(test_items)

        end = perf_counter()

        results.append(end - start)

    return sum(results) / repeats

def run_benchmark() -> list[dict]:
    benchmarks = []

    sorts = {
        "insertion_sort": insertion_sort,
        "merge_sort": merge_sort,
    }

    generators = {
        "random": generate_random,
        "sorted": generate_sorted,
        "reversed": generate_reversed,
        "nearly_sorted": generate_nearly_sorted,
        "duplicates": generate_duplicates,
    }

    sizes = [100, 1000, 10000]
    repeats = 5

    for size in sizes:
        for generator_type, generator_func in generators.items():
            list_for_sorts = generator_func(size)

            for sort_type, sort_func in sorts.items():
                benchmarks.append({"algorithm": sort_type,
                                   "dataset": generator_type,
                                   "size": size,
                                   "repeats": repeats,
                                   "mean_time": measure(sort_func, list_for_sorts, repeats)})

    return benchmarks

def save_benchmark(benchmarks: list[dict], path: str) -> None:
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["algorithm", "dataset", "size", "repeats", "mean_time"])

        writer.writeheader()
        writer.writerows(benchmarks)

if __name__ == "__main__":
    print("Запуск benchmark...")
    benchmarks = run_benchmark()
    save_benchmark(benchmarks, "benchmark.csv")
    print("Результаты сохранены в benchmark.csv")