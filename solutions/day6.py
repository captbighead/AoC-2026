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
	grid_graph = parse(lines)

	# If we know how long each side of the grid is, we can find out how many 
	# steps in from the corner is the center. 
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
	
	# Take a number of steps that will put you halfway along the diagonal; that
	# is your middle light. 
	for i in range(grid_edge_length//2):
		v, es = next_corner(v, es)
	
	return v

def traverse_diagonal(graph, cell, fwds):
	fwd_1, fwd_2 = fwds
	diags = graph[fwd_1].intersection(graph[fwd_2])
	diags.remove(cell)
	next_c = diags.pop()
	next_fwds = graph[next_c].difference(fwds)
	return next_c, next_fwds

def traverse_edge(graph, cell, last_cell):
	cell_neighbours = graph[cell].copy()
	cell_neighbours.remove(last_cell)

	if len(cell_neighbours) == 1:
		return cell_neighbours.pop(), cell

	opt_1, opt_2 = cell_neighbours
	if len(graph[opt_1]) < 4:
		return opt_1, cell
	else:
		return opt_2, cell
	
def print_map(xy_id, l):
	with open(f"print_maps\\day_6.txt", "w") as f:
		print("."*(l*5+1), file=f)
		for y in range(l):
			print(".", end="", file=f)
			for x in range(l):
				id = xy_id.get((x, y), -1)
				val = f"{id:04d}" if id != -1 else "____"
				print(f"{val}.", end="", file=f)
			print("\n", end="", file=f)
			print("."*(l*5+1), file=f)


def do_part_two_for(lines):
	# Alternative traversal technique: Start at a corner, it's (0, 0). Pick a 
	# neighbour. It's (1, 0). (1, 0) has three neighbours, one of which we've
	# already positioned, one which is directly south, and another which is 
	# directly east (it's also an edge cell, with 3 neighbours)
	grid_graph = parse(lines)
	grid_size = int(sqrt(len(grid_graph.keys())))

	# Haven't committed to a way to represent this yet, so I'm just gonna cover
	# my bases. 
	unmapped = set([c for c in grid_graph.keys()])
	map_id_xy = {}
	map_xy_id = {}
	def log_cell(id, xy):
		map_id_xy[id] = xy
		map_xy_id[xy] = id
		unmapped.remove(id)

	# Isolate any corner. It's now the NW most corner. Save its neighbours; they
	# will be our launching off points to define the space. 
	for origin, origin_es in grid_graph.items():
		if len(origin_es) == 2:
			break
	log_cell(origin, (0, 0))

	# Now define the x=y line, the same way we did in P1, but complete this time
	cell = origin
	cell_es = origin_es
	steps = 0
	while len(cell_es) == 2:
		cell, cell_es = traverse_diagonal(grid_graph, cell, cell_es)
		steps += 1
		log_cell(cell, (steps, steps))
	
	# Now we'll pick one of the origin neighbours to be east, and the other to 
	# be south. We'll then fill out those lines too. 
	east, south = origin_es
	last = origin

	# First east 
	steps = 1
	while steps < grid_size:
		log_cell(east, (steps, 0))
		east, last = traverse_edge(grid_graph, east, last)
		steps += 1

	# Then reset to do south
	last = origin
	steps = 1
	while steps < grid_size:
		log_cell(south, (0, steps))
		south, last = traverse_edge(grid_graph, south, last)
		steps += 1
	
	print_map(map_xy_id, grid_size)
		


	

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
	print(f"PART TWO\n--------\n")
	print(f"This is the prompt for Part Two of the problem.\n")

	results = do_part_two_for(example_lines)
	print(f"When we do part two for the example input:")
	print(f"\tThe co-ordinates of {P2_KEY_EX[0]} is {results}")
	print(f"\tWe expected: (12, 22)\n")

	results = do_part_two_for(input_lines)
	print(f"When we do part two for the actual input:")
	print(f"\tThe co-ordinates of {P2_KEY[0]} is {results}\n")

def print_header():
	print("--- DAY 6: OBSCURED AIRFIELD ---\n")
