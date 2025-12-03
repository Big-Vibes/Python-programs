import curses
import time
import random
from curses import wrapper

def StartScreen(stdscr):
    stdscr.clear()
    stdscr.addstr( "Welcome to the speed typing test! ")
    stdscr.addstr( "\n press any key ")
    stdscr.refresh()
    stdscr.getkey()  

def DisplayText(stdscr, target, current, wpm = 0):
    stdscr.addstr(target)
    stdscr.addstr(1, 0,f"WPM: {wpm}")


    for i, char in enumerate (current):
         CorrecChar = target[i]
         color = curses.color_pair(1)
         if char != CorrecChar:
              color= curses.color_pair(2)

         stdscr.addstr(0, i, char, color )

def loadTxt():
     with open ("TheText.txt", "r") as f:
          lines = f.readlines()
          return random.choice(lines).strip()

def WpmText(stdscr):
    TargetText = loadTxt()
    CurrentText = []
    wpm = 0
    StartTime = time.time()
    stdscr.nodelay(True)


    while True:
        TimeElapsed = max(time.time() - StartTime, 1)
        wpm = round((len(CurrentText) / (TimeElapsed / 60)) /5)

        stdscr.clear()
        DisplayText(stdscr, TargetText, CurrentText, wpm)
        stdscr.refresh()

        if "".join (CurrentText) == TargetText:
             stdscr.nodelay(False)
             break

        try:
            key = stdscr.getkey()
        except:
             continue


        if ord(key) == 27:
            break
        if key in ("KeyBackspace", '\b', '\x7f'):
            if len(CurrentText) > 0:
                CurrentText.pop()
        elif len(CurrentText) < len(TargetText):
                CurrentText.append(key)        

def main(stdscr):
    curses.init_pair(1, curses.COLOR_RED, curses.COLOR_WHITE)
    curses.init_pair(2,curses.COLOR_GREEN, curses.COLOR_BLUE)
    curses.init_pair(3,curses.COLOR_WHITE, curses.COLOR_BLUE)
    StartScreen(stdscr)
    while True:
        WpmText(stdscr)
        stdscr.addstr(2, 0, "You Complet the text! press any key to continue")
        key = stdscr.getkey()
        if ord(key) == 27: 
             break
wrapper(main)