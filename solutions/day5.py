# Imports from personal library
import utilities.io as io
from itertools import product
from collections import deque

try:
	input_lines = io.read_input_as_lines(5)
	example_lines = io.read_example_as_lines(5)
except:
	input_lines = ["Input Lines Not Found"]
	example_lines = ["Example"]

def generate_buttons(line:str):
	buttons = [t[1:-1] for t in line.split(" ")]
	funcs = {}
	for btn in buttons: 
		if len(btn) == 1:
			fn = lambda mem, btn=btn: mem * 10 + int(btn)
		if btn[0] == "*":
			fn = lambda mem, btn=btn: mem * int(btn[1:])
		if btn[0] == "/":
			fn = lambda mem, btn=btn: mem // int(btn[1:])
		if btn == "oct":
			fn = lambda mem: int(format(mem, 'o'))
		if btn == 'bksp':
			fn = lambda mem: mem // 10
		if len(btn.split("->")) == 2:
			ab = [t for t in btn.split("->")]
			fn = lambda mem, ab=ab: int(str(mem).replace(ab[0], ab[1]))
		funcs[btn] = fn
	return funcs

def do_part_one_for(lines):
	btns = generate_buttons(lines[0])
	trio_space = set([])
	for a, b, c in product(btns.keys(), repeat=3):
		mem = 0
		# print(f"{mem} -> [{a}] -> ", end="")	# Debugging: 
		mem = btns[a](mem)
		# print(f"{mem} -> [{b}] -> ", end="")	# Debugging: 
		mem = btns[b](mem)
		# print(f"{mem} -> [{c}] -> ", end="")	# Debugging: 
		mem = btns[c](mem)
		# print(f"{mem}")							# Debugging: 
		trio_space.add(mem)
	return sum(trio_space)

def do_part_two_for(lines):
	buttons = [fn for fn in generate_buttons(lines[0]).values()]
	searched = set([0])
	search_space = deque([(0, fn) for fn in buttons])
	while search_space:
		mem, btn = search_space.popleft()
		out = btn(mem)
		if out not in searched and len(str(out)) <= 4:
			searched.add(out)
			search_space.extend([(out, fn) for fn in buttons])
	return sum(searched)

def solve_p1():
	print(f"PART ONE\n--------\n")
	print(f"This is the prompt for Part One of the problem.\n")

	results = do_part_one_for(example_lines)
	print(f"When we do part one for the example input:")
	print(f"\tThe sum of numbers they can input with just three button presses "
		  f"is {results}")
	print(f"\tWe expected: 4268\n")

	results = do_part_one_for(input_lines)
	print(f"When we do part one for the actual input:")
	print(f"\tThe number of numbers they can input with just three button press"
		  f"es is {results}\n")

def solve_p2():
	print(f"PART TWO\n--------\n")
	print(f"This is the prompt for Part Two of the problem.\n")

	results = do_part_two_for(example_lines)
	print(f"When we do part two for the example input:")
	print(f"\tThe sum of the full space of numbers that can be generated (with "
		  f"4 digits or fewer) is {results}")
	print(f"\tWe expected: 35332647\n")

	results = do_part_two_for(input_lines)
	print(f"When we do part two for the actual input:")
	print(f"\tThe sum of the full space of numbers that can be generated (with "
		  f"4 digits or fewer) is {results}\n")

def print_header():
	print("--- DAY 5: RHYTHMIC FACTORY ---\n")
