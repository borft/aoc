import os, sys
from concurrent.futures import ProcessPoolExecutor


def input(test: bool = False) -> list:

	if test:
		filename = 'test.txt'
	else:
		filename = 'input.txt'
	filename = os.path.dirname(os.path.realpath(sys.argv[0])) + '/' + filename


	ret = []
	with open(filename, 'r') as file:
		for line in file:
			ret.append(line.strip())
	return ret


def str_replace(string: str, index: int, replace: str) -> str:
	return string[0:index] + replace + string[index+1:]

def sorted_dict(x: dict, reverse: bool = False) -> dict:
	 return sorted(x.items(), key=lambda kv: kv[1], reverse=reverse)


import time
from contextlib import contextmanager

@contextmanager
def measure_us(label: str = "Block"):
    start_ns = time.perf_counter_ns()
    try:
        yield
    finally:
        elapsed_us = (time.perf_counter_ns() - start_ns) / 1_000
        print(f"{label}: {elapsed_us:.2f} µs")



def run_multi(method, task_args, max_workers=15, initializer=None, initargs=None):
	with ProcessPoolExecutor(
		max_workers=max_workers,
		initializer=initializer,
		initargs=initargs
	) as executor:

		for result in executor.map(method, task_args):
			yield result
