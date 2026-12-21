# Imports from personal library
from utilities.vector import vector
import utilities.algos as algos
import utilities.io as io

# Imports from standard libraries I find myself using all the time
from collections import defaultdict
from collections import deque

try:
	input_lines = io.read_input_as_lines(3)
	example_lines = io.read_example_as_lines(3)
except:
	input_lines = ["Input Lines Not Found"]
	example_lines = ["Example"]


def do_part_one_for_examples(lines):
	"""Multiple examples were given and we'll use them all.
	"""
	cases = []
	for l in lines:
		if l == "":
			cases.append([0, []])
		elif len(l) <= 2:
			cases[-1][0] = int(l)
		else:
			cases[-1][1].append(l)
	
	result_set = []
	for expected, grid in cases:
		result_set.append((expected, do_part_one_for(grid)))
	return result_set

def do_part_one_for(lines):
	width = len(lines[0])
	trees = set([])
	for y in range(len(lines)):
		for x in range(len(lines[0])):
			if lines[y][x] == "#":
				trees.add((x, y))
	
	squares = 0
	for t in trees:
		x, y = t
		bound = width - min(t)
		for sz in range(1, bound):
			east = (x + sz, y) in trees
			south = (x, y + sz) in trees
			southeast = (x + sz, y + sz) in trees
			if south and east and southeast:
				squares += 1

	return squares


def do_part_two_for(lines):
	pass

def solve_p1():
	print(f"PART ONE\n--------\n")
	print(f"Count squares in the tree plot to find out if it's natural or not"
		  "\n")

	results = do_part_one_for_examples(example_lines)
	print(f"When we do part one for the example inputs:")
	i = 0
	for expected, actual in results:
		print(f"\tFor example {i} we expected {expected} and produced {actual}")
	print()

	results = do_part_one_for(input_lines)
	print(f"When we do part one for the actual input:")
	print(f"\tThe number of squares is {results}\n")

def solve_p2():
	return
	print(f"PART TWO\n--------\n")
	print(f"This is the prompt for Part Two of the problem.\n")

	results = do_part_two_for(example_lines)
	print(f"When we do part two for the example input:")
	print(f"\tThe <THING THEY WANT> is {results}")
	print(f"\tWe expected: <SOLUTION THEY WANT>\n")

	results = do_part_two_for(input_lines)
	print(f"When we do part two for the actual input:")
	print(f"\tThe <THING THEY WANT> is {results}\n")

def print_header():
	print("--- DAY 3: FOGGY FOREST ---\n")
