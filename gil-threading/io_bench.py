# io_bench.py
# Usage: python io_bench.py
# Requires: pip install requests

import os
from time import perf_counter
from concurrent.futures import ThreadPoolExecutor
import requests

URLS = [f"https://httpbin.org/delay/1" for _ in range(8)]

def fetch(url: str) -> int:
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    return len(r.content)

def run_sequential(urls):
    t0 = perf_counter()
    sizes = [fetch(u) for u in urls]
    return perf_counter() - t0, sizes

def run_threads(urls, workers=8):
    t0 = perf_counter()
    with ThreadPoolExecutor(max_workers=workers) as ex:
        sizes = list(ex.map(fetch, urls))
    return perf_counter() - t0, sizes

if __name__ == "__main__":
    workers = min(8, os.cpu_count() or 4)
    print(f"I/O benchmark: {len(URLS)} HTTP GETs")
    t_seq, s_seq = run_sequential(URLS)
    print(f"Sequential:       {t_seq:6.3f} s  bytes[0]={s_seq[0]}")

    t_thr, s_thr = run_threads(URLS, workers)
    print(f"Threading ({workers}): {t_thr:6.3f} s  bytes[0]={s_thr[0]}")

    assert s_seq == s_thr
