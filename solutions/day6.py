# Imports from personal library
from utilities.vector import vector
import utilities.algos as algos
import utilities.io as io

# Imports from standard libraries I find myself using all the time
from collections import defaultdict
from collections import deque

# Imports for this problem specifically. 
from math import sqrt

try:
	input_lines = io.read_input_as_lines(6)
	example_lines = io.read_example_as_lines(6)
	P2_KEY_EX = (7, {1: (11, 20), 2: (10, 22), 3: (12, 20)})
	P2_KEY = (2026, {1: (47, 30), 2: (29, 59), 3: (56, 35)})
except:
	input_lines = ["Input Lines Not Found"]
	example_lines = ["Example"]

def parse(lines):
	grid = defaultdict(set)
	for ln in lines:
		node_s, edges_s = ln.split("-")
		node, edges = int(node_s), [int(e_s) for e_s in edges_s.split(",")]
		for e in edges: 
			grid[node].add(e)
			grid[e].add(node)
	return grid



def do_part_one_for(lines):
	# Idea for finding the middle: We can easily identify the four corners. Let 
	# any corner be (0, 0). The two adjacencies it has are (1, 0) and (0, 1). 
	# Those two lights have two adjacencies themselves: (0, 0) which we already
	# know the identity of, and (1, 1). Because we know which of (1, 1)'s 4 
	# adjacencies are above and to the left of it, we can treat it and its two 
	# remaining neighbours the same way as we treated (0, 0), (1, 0), and (0, 1)
	# and repeat the entire exercise along the line y=x. The end of it will be
	# the opposite corner, and then the middle is the goal.
	grid_graph = parse(lines)
	grid_edge_length = int(sqrt(len(grid_graph.keys())))
	
	def next_corner(corner, es_set):
		# The nodes East and South of the corner have two neighbours in common:
		# the corner itself and the corner directly SW of it
		east, south = es_set
		es_shared = grid_graph[east].intersection(grid_graph[south])
		es_shared.remove(corner)
		next_c = es_shared.pop()

		# SW corner we're returning has 4 neighbours. The corners we used to 
		# find it are north and west of it. So its east and south neighbours are
		# the difference between the set of all neighbours and es_set. 
		next_es = grid_graph[next_c].difference(es_set)

		# next_c is the actual corner, and next_es lets us do this again if we
		# want to continue SE...
		return next_c, next_es

	# Isolate any corner. It's now the NW most corner
	for v, es in grid_graph.items():
		if len(es) == 2:
			break
	
	for i in range(grid_edge_length//2):
		v, es = next_corner(v, es)
	
	return v


def do_part_two_for(lines):
	pass

def solve_p1():
	print(f"PART ONE\n--------\n")
	print(f"This is the prompt for Part One of the problem.\n")

	results = do_part_one_for(example_lines)
	print(f"When we do part one for the example input:")
	print(f"\tThe ID of the light in the middle of the grid is {results}")
	print(f"\tWe expected: 6\n")

	results = do_part_one_for(input_lines)
	print(f"When we do part one for the actual input:")
	print(f"\tThe ID of the light in the middle of the grid is {results}\n")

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
	print("--- DAY 6: OBSCURED AIRFIELD ---\n")
