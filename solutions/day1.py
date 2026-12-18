# Imports from personal library
from utilities.vector import vector
import utilities.algos as algos
import utilities.io as io

# Imports from standard libraries I find myself using all the time
from collections import defaultdict
from collections import deque

try:
	input_lines = io.read_input_as_lines(1)
	example_lines = io.read_example_as_lines(1)
except:
	input_lines = ["Input Lines Not Found"]
	example_lines = ["Example"]

def do_part_one_for(lines):
	all_ids = defaultdict(int)
	for n in [int(ln) for ln in lines]:
		all_ids[n] += 1
	ids_sorted = sorted(all_ids.keys(), key=lambda x: all_ids[x], reverse=True)
	return ids_sorted[0] * ids_sorted[1] * ids_sorted[2]

def do_part_two_for(lines):
	all_ids = defaultdict(int)
	for n in [int(ln) for ln in lines]:
		all_ids[n] += 1
	ids_sorted = sorted(all_ids.keys(), key=lambda x: all_ids[x])
	return ids_sorted[0] * ids_sorted[1] * ids_sorted[2]

def solve_p1():
	print(f"PART ONE\n--------\n")
	print(f"From the provided list of IDs, find the three most common and then "
		  f"output their product.\n")

	results = do_part_one_for(example_lines)
	print(f"When we do part one for the example input:")
	print(f"\tThe product of the three most common IDs is {results}")
	print(f"\tWe expected: 186276\n")

	results = do_part_one_for(input_lines)
	print(f"When we do part one for the actual input:")
	print(f"\tThe product of the three most common IDs is {results}\n")

def solve_p2():
	print(f"PART TWO\n--------\n")
	print(f"This is the prompt for Part Two of the problem.\n")

	results = do_part_two_for(example_lines)
	print(f"When we do part two for the example input:")
	print(f"\tThe product of the three least common IDs is {results}")
	print(f"\tWe expected: 193050\n")

	results = do_part_two_for(input_lines)
	print(f"When we do part two for the actual input:")
	print(f"\tThe product of the three least common IDs is {results}\n")

def print_header():
	print("--- DAY 1: DUSTY SHED ---\n")
