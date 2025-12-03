import math
import random
import time

import pygame
pygame.init()

WIDTH, HEIGHT = 800, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT)) #window obj 1
pygame.display.set_caption("Aim Trainer") #cation for the window 2

#defing the custome invent, they are triggered at every x sec
TARGET_INCREMENT = 400 #13 create the event to be triggered
TARGET_EVENT = pygame.USEREVENT # 
TARGET_PADDING = 30 # how many pixel to be off the edge of screen

#FOR DISPLAY DRAWING (rgb, 0- no red, 25 - gree, 40- blue, max = 255)
BG_COLOR = (0, 25, 40) #17 

#30 Track the numb of lives remaining to end game
LIVES = 3

#33
TOP_BAR_HEIGHT = 50

#34 IN PYGAME: YOU NEED TO CREATE THE FONT OBJ AND RENDER INSTANCE OF THE FONT
LABEL_FONT = pygame.font.SysFont("comicsans", 24)



class Target: #8 target to view, so they can shrink and grow
    MAX_SIZE = 30
    GROWTH_RATE = 0.2 #to grow the target per frame
    COLOR = (255, 0, 0)
    SECOND_COLOR = (255, 255, 255)

    def __init__(self, x, y): #9 intialisation the construction for our target, self(Target), x and y are position,
        self.x = x
        self.y = y
        self.size = 0 # radius of target, start @ zero and be increased by Growth_Rate to the size of MAX_SIZE, and shrinks down to zero back
        self.grow = True # we make it true, but once it hit size of MAX_SIZE it turns to false

#size at which it grows
    def update(self): #10 method (to check if its growing or shrinking)
        if self.grow:
            self.size += self.GROWTH_RATE
            if self.size >= self.MAX_SIZE:
                self.size = self.MAX_SIZE
                self.grow = False
        else:
            self.size -= self.GROWTH_RATE
            if self.size <= 0:
                self.size = 0

#sizing, coloring positioning
    def draw(self, win): #11 function to draw the target on the screen, NT: (win, color, center of position and the radius),
        # pygame requires integer radii and positions for drawing
        pygame.draw.circle(win, self.COLOR, (int(self.x), int(self.y)), max(1, int(self.size)))
        pygame.draw.circle(win, self.SECOND_COLOR, (int(self.x), int(self.y)), max(1, int(self.size * 0.8)))
        pygame.draw.circle(win, self.COLOR, (int(self.x), int(self.y)), max(1, int(self.size * 0.6)))
        pygame.draw.circle(win, self.SECOND_COLOR, (int(self.x), int(self.y)), max(1, int(self.size * 0.4)))
    
    #26 handling the colliding
    def collide(self, x, y):
        dis = math.sqrt((x - self.x)**2 + ( y - self.y )**2) #distance to a point formular
        return dis <= self.size
   

# to display drawing
def draws(win, targets): #16 
    win.fill(BG_COLOR)

    for target in targets: #17 loop through targets
        target.draw(win)

    

def format_time(secs): #36 it will give a nicely formated time strings
    milli = math.floor(int(secs * 1000 % 1000)/100)
    seconds = int(round(secs % 60, 1))
    minutes = int(secs / 60)

    return f"{minutes:02d}:{seconds:02d}.{milli}"

#29 statistis
def draw_top_bar(win, elapsed_time, target_pressed, misses):
    pygame.draw.rect(win, "grey", (0,0,WIDTH, TOP_BAR_HEIGHT)) #33
    time_label = LABEL_FONT.render(f"Time: {format_time(elapsed_time)}", 1, "black") #35

    speed = round(target_pressed / elapsed_time, 1) #38 speed of pressing target
    speed_label = LABEL_FONT.render(f"Speed: {speed} t/s", 1,"black")

    hits_label = LABEL_FONT.render(f"Hits: {target_pressed}", 1,"black") #39 to display the hit target

    lives_label = LABEL_FONT.render(f"Lives: {LIVES - misses}", 1,"black") #40 to display the lives remaing


    win.blit(time_label, (5,5)) #37 to display time_label 
    win.blit(speed_label, (200,5)) #38 to display speed_label 
    win.blit(hits_label, (450,5)) #39 to display speed_label 
    win.blit(lives_label, (650,5)) #40 to display speed_label 

    #41 end game
def end_screen(win, elapsed_time, target_pressed, clicks):  
    win.fill(BG_COLOR) #42 clear the page, and diplay this
    time_label = LABEL_FONT.render(f"Time: {format_time(elapsed_time)}", 1, "white") #35

    speed = round(target_pressed / elapsed_time, 1) #43 speed of pressing target
    speed_label = LABEL_FONT.render(f"Speed: {speed} t/s", 1,"white")

    hits_label = LABEL_FONT.render(f"Hits: {target_pressed}", 1,"white") #43  to display the hit target

    accuracy = round(target_pressed / clicks*100 , 1)  #44 numb of target we pressed divided by numb of clicks we have
    accuracy_label = LABEL_FONT.render(f"Accuracy: {accuracy}%", 1,"white") #44 to display the hit target

    win.blit(time_label, (get_middle(time_label),100)) #47 to display on the middle of the screen for time_label 
    win.blit(speed_label, (get_middle(speed_label),200)) #47 to display on the middle of the screen for speed_label 
    win.blit(hits_label, (get_middle(hits_label),300)) #47 to display on the middle of the screen for speed_label 
    win.blit(accuracy_label, (get_middle(accuracy_label),400)) #45 to display Accuracy 

    #48 want it to pause until user press something
    pygame.display.update()

    run = True

    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or event.type == pygame.KEYDOWN:
                quit() #to quit the python prog

            # use this
            # if event == pygame.KEYDOWN:
            #     run = False
            #     break #49 to exit the loop

    #46 to display in the middle of the sceen
def get_middle(surface):
    return  WIDTH/2 - surface.get_width()/2 #46


    


def main(): #3
    run = True
    # Creating a custom invent
    targets = [] #12 create a list, to store all the diff target, loop through and update the size, draw on the screen, and at every x sec place a new target on the screen.

    #regulate the speed at which it runs(frame rate)
    clock = pygame.time.Clock() #21 create a clock obj

    #23 target collision, func to click and record 
    target_pressed = 0 
    clicks = 0
    misses = 0
    start_time = time.time()

# TAKE PARTICULAR EVENT AT THIS PATICULAR TIME USING (TARGET_INCREMENT TIME)
    pygame.time.set_timer(TARGET_EVENT, TARGET_INCREMENT) #14

    while run: #4
        #runs the while loop at 60frames per sec
        clock.tick(60) #21 run at 60 frame per sec

        #25 for succesfull click when the mouse collide with the target
        click = False

        mouse_pos = pygame.mouse.get_pos() #28 get mouse position
        elapsed_time = time.time() - start_time #32




        for event in pygame.event.get(): #5 to close a window
            if event.type == pygame.QUIT:
                run = False
                break

            #LISTEN FOR THE ENVENT, When called it appears on the screen
            if event.type == TARGET_EVENT: #15 
                x = random.randint(TARGET_PADDING, WIDTH - TARGET_PADDING) # x random genrate position, and add to target LIST
                y = random.randint(TARGET_PADDING + TOP_BAR_HEIGHT, HEIGHT - TARGET_PADDING) #same for y
                target = Target(x,y)
                targets.append(target)
            
            if event.type == pygame.MOUSEBUTTONDOWN: #25 ADDING WHEN CLICKED
                click = True
                clicks += 1 #increment the numb of clicks

        #call the draw function
        for target in targets[:]: #20 update all the target before drawing (iterate over a copy to allow removals)
            target.update()

            if target.size == 0: #22 to remove the target once it reaches zero
                targets.remove(target)
                misses += 1 #24 to record the target missed
                continue

                #27 colliding to diff targets, after clicking the mouse
            if click and target.collide(*mouse_pos):
                targets.remove(target)
                target_pressed += 1

        if misses >= LIVES: #30 just end the game
            end_screen(WIN, elapsed_time, target_pressed, clicks) # 50 call end_screen


        draws(WIN, targets) #19 calling the functon

        draw_top_bar(WIN,elapsed_time, target_pressed, misses ) #31
        pygame.display.update() #18 display draw all the things rendered, when the update function is called

    pygame.quit() #6 to quit the pygame window

if __name__ == "__main__": #7 to run main  and excecute the file directly, NT: it allows us to import function and wont let the main to run
    main()

