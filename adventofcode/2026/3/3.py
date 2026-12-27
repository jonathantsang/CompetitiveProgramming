# aoc_template.py


import pathlib

import sys

import io, os, math

from itertools import product
from collections import Counter, defaultdict
#input = io.BytesIO(os.read(0,os.fstat(0).st_size)).readline
# WARNING
# this turns binary strings ex. "0011" to ints by default
# making rr(), read impossible as a string

rr = lambda: input()
rri = lambda: int(input())
rrm = lambda: list(map(int, input().split()))


def parse(puzzle_input):

    """Parse input."""
    vals = []
    for line in puzzle_input.splitlines():
        vals.append(line)
    return vals
    
def add_points(a,b):
    return a[0] + b[0], a[1] + b[1]


def subtract_points(a,b):
    return a[0] - b[0], a[1] - b[1]


def part1(data):
    """Solve part 1."""
    grid = data
    n,m=len(grid),len(grid[0])
    
    squares = 0
    
    def search(j,i,grid):
        print("search: ", j, i)
        count = 0
        valid = True
        OOB = False
        
        mult = 1
        ops=[(0,1),(1,0),(1,1)]
        while valid:
            for dx,dy in ops:
                dy = j + dy * mult
                dx = i + dx * mult
                if dy >= n or dx >= m:
                    valid = False
                    OOB = True
                    break
                elif grid[dy][dx] != '#':
                    valid = False
                
            if valid:
                count += 1
            elif OOB:
                break
            
            valid = True
            mult += 1
        return count
    
    
    for j in range(n):
        for i in range(m):
            if grid[j][i] == '#':
                squares += search(j,i,grid)
            
    return squares
        

def part2(data):

    """Solve part 2."""
    
    # had to overhaul soln with help from https://aoc.winslowjosiah.com/solutions/2026/day/3/
    grid = data
    n,m=len(grid),len(grid[0])
    
    squares = 0
    
    points = []
    for j in range(n):
        for i in range(m):
            if grid[j][i] == '#':
                points.append((j,i))

    
    # Each pair of points could form one side of a square
    for p1, p2 in product(points, repeat=2):
        dr, dc = subtract_points(p2, p1)
        
        if dr < 0 or dc <= 0:
            continue

        offset = (dc, -dr)
        p3, p4 = add_points(p1, offset), add_points(p2, offset)
        if p3 in points and p4 in points:
            squares += 1

            
    return squares


def solve(puzzle_input):

    """Solve the puzzle for the given input."""

    data = parse(puzzle_input)

    solution1 = part1(data)

    solution2 = part2(data)


    return solution1, solution2


if __name__ == "__main__":

    for path in sys.argv[1:]:

        print(f"{path}:")

        puzzle_input = pathlib.Path(path).read_text().strip()

        solutions = solve(puzzle_input)

        print("\n".join(str(solution) for solution in solutions))
