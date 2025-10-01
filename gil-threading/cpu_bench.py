
# Optional: python cpu_bench.py 36 8   # n=36, 8 tasks

import sys
from time import perf_counter
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
from functools import lru_cache
from multiprocessing import cpu_count

def fib_naive(n: int) -> int:
    if n < 2:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)

def run_sequential(n, tasks):
    t0 = perf_counter()
    out = [fib_naive(n) for _ in range(tasks)]
    return perf_counter() - t0, out

def run_threads(n, tasks, workers):
    t0 = perf_counter()
    with ThreadPoolExecutor(max_workers=workers) as ex:
        out = list(ex.map(fib_naive, [n] * tasks))
    return perf_counter() - t0, out

def run_processes(n, tasks, workers):
    t0 = perf_counter()
    with ProcessPoolExecutor(max_workers=workers) as ex:
        out = list(ex.map(fib_naive, [n] * tasks))
    return perf_counter() - t0, out

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 36
    tasks = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    workers = cpu_count()

    print(f"CPU benchmark: fib_naive(n={n}) x {tasks} tasks")
    print(f"Detected CPU cores: {workers}")

    t_seq, out_seq = run_sequential(n, tasks)
    print(f"Sequential:      {t_seq:8.3f} s  result={out_seq[0]}")

    t_thr, out_thr = run_threads(n, tasks, workers)
    print(f"Threading ({workers}): {t_thr:8.3f} s  result={out_thr[0]}")

    t_mp, out_mp = run_processes(n, tasks, workers)
    print(f"Multiproc ({workers}): {t_mp:8.3f} s  result={out_mp[0]}")

    assert out_seq == out_thr == out_mp
