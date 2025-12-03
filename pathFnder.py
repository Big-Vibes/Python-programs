import curses
from curses import wrapper
import queue
import time

maze = [
    [ "#", "#", "#", "O", "#", "#", "#", "#"],
    [ "#", "#", "#", " ", "#", " ", "#", "#"],
    [ "#", " ", " ", " ", " ", " ", " ", "#"],
    [ "#", " ", "#", " ", " ", " ", " ", "#"],
    [ "#", " ", "#", "#", "#", "#", " ", "#"],
    [ "#", " ", "#", "#", "#", "#", " ", "#"],
    [ "#", " ", " ", " ", " ", " ", " ", "#"],
    [ "#", "#", "#", "#", "#", "X", "#", "#"]
]

def prtMaze(maze, stdsrc, path = []):
    Red = curses.color_pair(1)
    Blue= curses.color_pair(2)

    for i, row in enumerate(maze):
        for j, value in enumerate(row):
            if(i,j) in path:
                stdsrc.addstr(i,j*2, "X", Red)
            else:
                stdsrc.addstr(i,j*2, value, Blue)

def Findstart(maze, start):
    for i, row in enumerate(maze):
        for j, value in enumerate(row):
            if value == start:
                return i,j
    return None

def FindPath(maze, stdscr):
    start = "O"
    end = "X"
    startPos = Findstart(maze,start)

    q = queue.Queue()
    q.put((startPos, [startPos]))

    visited = set()

    while not q.empty():
        currentPos, path = q.get()
        row, col = currentPos

        stdscr.clear()
        prtMaze(maze, stdscr, path)
        stdscr.refresh()
        time.sleep(0.30)

        if maze[row][col] == end:
            return path
        
        neighbors = findNeighbors(maze, row, col)
        for neighbor in neighbors:
            if neighbor in visited:
                continue
            r, c = neighbor
            if maze[r][c] =="#":
                continue
            visited.add(neighbor)

            newPath = path + [neighbor]
            q.put((neighbor, newPath))
            


def findNeighbors(maze, row, col):
    neighbors = []

    if row > 0: # up
        neighbors.append((row - 1, col))
    if row + 1< len(maze): # down
        neighbors.append((row + 1 , col))
    if col > 0: #Left
        neighbors.append((row, col - 1)) 
    if col + 1 < len(maze[0]):
        neighbors.append((row, col + 1))

    return neighbors



def main(stdscr):
    curses.init_pair(1, curses.COLOR_BLACK, curses.COLOR_RED)
    curses.init_pair(2, curses.COLOR_YELLOW, curses.COLOR_BLUE)
    
    FindPath(maze, stdscr)
    stdscr.getch()

wrapper(main)