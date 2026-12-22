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
	example_lines_2 = io.read_example_as_lines(3, 2)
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

def do_part_two_for_examples(lines):
	"""Multiple examples were given and we'll use them all.
	"""
	cases = []
	for l in lines:
		if l == "":
			cases.append([0, []])
		elif len(l) <= 3:
			cases[-1][0] = int(l)
		else:
			cases[-1][1].append(l)
	
	result_set = []
	for expected, grid in cases:
		result_set.append((expected, do_part_two_for(grid)))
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
	width = len(lines[0])
	trees = set([])
	for y in range(len(lines)):
		for x in range(len(lines[0])):
			if lines[y][x] == "#":
				trees.add((x, y))
	
	# Part Two is just an application of Part One, but we can have a larger size
	# for each side, and the sides can be sloped.
	squares = 0
	for t in trees:
		x, y = t

		# I know the bound to check is larger, but I haven't reasoned out how 
		# much larger. I'll try one less than doubling the width, because I know
		# that the slope has to be expressed as int(rise)/int(run), and the 
		# largest possible rise or run would be the side length of the square 
		# map. I also know that it can't possibly be that high, because you 
		# wouldn't be able to fit a rotated square of that size in the map. Any
		# size you *could* do would be smaller, though. 
		#
		# Update: Both 1 + width and 2 * width work, but obviously 1 + width is 
		# much faster.
		bound = 1 + width
		for sz in range(1, bound):
			# Now, for every size, we have to consider every way we could 
			# arrange that into a slope. We can have a slope of 0 (no change 
			# along the y axis; aka the part 1 solution), or a slope of: 
			# (sz-i / i) for all i from 1 to sz-1. We *can't* do a slope to a 
			# point directly below us (or rather, if we did, we'd no longer be 
			# building the square from the top left corner anymore).
			for run in range(sz):
				rise = sz - run
				dx, dy = t
				still_a_tree = True
				for i in range(3):
					dx += run
					dy += rise
					if (dx, dy) not in trees:
						still_a_tree = False
						break
					old_run, old_rise = run, rise
					run = -old_rise
					rise = old_run
				if still_a_tree: 
					squares += 1
	return squares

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
	print(f"PART TWO\n--------\n")
	print(f"Count squares, accounting for rotations.\n")

	results = do_part_two_for_examples(example_lines_2)
	print(f"When we do part one for the example inputs:")
	i = 0
	for expected, actual in results:
		print(f"\tFor example {i} we expected {expected} and produced {actual}")
	print()

	results = do_part_two_for(input_lines)
	print(f"When we do part two for the actual input:")
	print(f"\tThe number of squares, allowing for rotations is {results}\n")

def print_header():
	print("--- DAY 3: FOGGY FOREST ---\n")
