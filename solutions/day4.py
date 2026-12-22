# Imports from personal library
from utilities.vector import vector
import utilities.algos as algos
import utilities.io as io

# Imports from standard libraries I find myself using all the time
from collections import defaultdict
from collections import deque

try:
	input_lines = io.read_input_as_lines(4)
	example_lines = io.read_example_as_lines(4)
	example_lines_2 = io.read_example_as_lines(4, 2)
except:
	input_lines = ["Input Lines Not Found"]
	example_lines = ["Example"]

def p1_barcode_solve(code):
	# From the minimum possible number of instructions of 1, try to lock in a 
	# set and see if it works. Wildcards can be filled the first time they would
	# need to be resolved, and if ever you try to plaster an instruction set on
	# the next segment of the code and it clashes, you know that code length 
	# won't work!
	for l in range(1, len(code)):
		cursor = 0
		insts = [c for c in code[:l]]
		its_good = True
		while cursor < len(code) and its_good:
			cursor += l
			for i in range(l):
				# If we hit the end of the code we're done! 
				if cursor + i >= len(code):
					break

				# If our values are equal, or the full code is a wild card, then
				# this check isn't a conflict, and we continue on. 
				if insts[i] == code[cursor + i] or code[cursor + i] == "?":
					continue

				# Implicit: There's a mismatch. If the instruction set has the 
				# flexibility to change to the new value, then do so:
				if insts[i] == "?":
					insts[i] = code[cursor + i]
					continue

				# Implicit: There's an incompatible mismatch we can't recover 
				# from. It's no longer good, this l doesn't work. 
				its_good = False
		if its_good:
			return l
	return len(code)

def do_part_one_for(lines):
	total_instrs = 0
	for barcode in lines:
		total_instrs += p1_barcode_solve(barcode)
	return total_instrs

def do_part_two_for(lines):
	# print("".join(lines))		# inspection to see if it's a "join" issue
	# (It was actually a "wrong example" issue ;))
	return p1_barcode_solve("".join(lines))

def solve_p1():
	print(f"PART ONE\n--------\n")
	print(f"What is the minimum number of instructions you can use to fill out "
		  f"the bar codes?\n")

	results = do_part_one_for(example_lines)
	print(f"When we do part one for the example input:")
	print(f"\tThe total number of required instructions is {results}")
	print(f"\tWe expected: 16\n")

	results = do_part_one_for(input_lines)
	print(f"When we do part one for the actual input:")
	print(f"\tThe total number of required instructions is {results}\n")

def solve_p2():
	print(f"PART TWO\n--------\n")
	print(f"Okay but do it again with one the input as one big barcode. .\n")

	results = do_part_two_for(example_lines_2)
	print(f"When we do part two for the example input:")
	print(f"\tThe total number of required instructions is {results}")
	print(f"\tWe expected: 16 again\n")

	results = do_part_two_for(input_lines)
	print(f"When we do part two for the actual input:")
	print(f"\tThe total number of required instructions is {results}\n")

def print_header():
	print("--- DAY 4: PERILOUS PIER ---\n")
