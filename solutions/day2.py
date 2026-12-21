# Imports from personal library
from utilities.vector import vector
import utilities.algos as algos
import utilities.io as io

# Imports from standard libraries I find myself using all the time
from collections import defaultdict
from collections import deque

try:
	input_lines = io.read_input_as_lines(2)
	example_lines = io.read_example_as_lines(2)
	example_lines_p2 = io.read_example_as_lines(2, 2)

except:
	input_lines = ["Input Lines Not Found"]
	example_lines = ["Example"]

def exec_farm_program(farm_program):
	indices = {c:i for i, c in enumerate("roygbv")}
	pos = 0
	dist = 0
	for c in farm_program:
		nxt = indices[c]
		dist += (6 + (nxt - pos)) if nxt <= pos else (nxt - pos)
		pos = nxt
	return dist

def do_part_one_for(lines):
	program = lines[0]
	return exec_farm_program(program)

def do_part_two_for(lines):
	# To maximize distance travelled; we would always need to pick the 'next' 
	# instruction with the furthest distance from current, which will always be
	# the same location as the current one until there are none left. 
	program = lines[0]
	count_letter = lambda l : len(program) - len(program.replace(l, ""))
	instrs = {k: count_letter(k) for k in "roygbv"}
	program = "".join([l * instrs[l] for l in "rvbgyo"])
	return exec_farm_program(program)


def solve_p1():
	print(f"PART ONE\n--------\n")
	print(f"How far does the robot go with the given program?\n")

	results = do_part_one_for(example_lines)
	print(f"When we do part one for the example input:")
	print(f"\tThe distance traveled on the given program is {results}")
	print(f"\tWe expected: 30\n")

	results = do_part_one_for(input_lines)
	print(f"When we do part one for the actual input:")
	print(f"\tThe distance traveled on the given program is {results}\n")

def solve_p2():
	print(f"PART TWO\n--------\n")
	print(f"How far does the robot go given an optimized version of the program"
		  "?\n")

	results = do_part_two_for(example_lines_p2)
	print(f"When we do part two for the example input:")
	print(f"\tThe distance travelled is {results}")
	print(f"\tWe expected: 103\n")

	results = do_part_two_for(input_lines)
	print(f"When we do part two for the actual input:")
	print(f"\tThe distance travelled is {results}\n")

def print_header():
	print("--- DAY 2: FULMINATING FARMLAND ---\n")
