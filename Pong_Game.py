##import pygame
##import random
##from pygame.locals import *
##pygame.init()
##def pong():
##    screen = pygame.display.set_mode((600,600))
##    color1 = (255,0,0)
##    color2 = (0,255,0)
##    color3 = (0,0,255)
##    color4 = (0,0,0)
##    x = 0
##    y = 50         # X and Y for the Red Rectangle
##    x2 = 580
##    y2 = 50      # X and Y Green Rectangle
##    x3 = 300
##    y3 = 300      # X and Y for the Circle
##    smooth_movement1 = False   # This is to make the objects move smoothly
##    smooth_movement2 = False
##    smooth_movement3 = False
##    smooth_movement4 = False
##    reverse_movement = False     # This variable is used to program the reverse movement of the circle
##    vertical_movement = False
##    score_1 = 0
##    score_2 = 0
##    pygame.display.set_caption("Testing Game")
##    def text(textmessage,x,y,size,color):
##        fontobject = pygame.font.Font("SourceSansPro-Black.ttf",size)
##        messageobject = fontobject.render(textmessage,True,color)
##        screen.blit(messageobject,(x,y))
##    clock = pygame.time.Clock()
##    while True:
##        screen.fill(color4)
##        pygame.draw.rect(screen, color1, (x,y,20,150), 0)
##        pygame.draw.rect(screen, color2, (x2,y2,20,150), 0)
##        pygame.draw.circle(screen, color3, (x3,y3), 30, 0)
##        clock.tick(180)
##        text("Red team's score is: " + str(score_1),20,10,20,color1)
##        text("Green team's score is: " + str(score_2),350,10,20,color2)
##        if smooth_movement1 == True:    # These are if conditions checking for the smooth movement variable for the paddles
##            y = y - 1
##        if smooth_movement2 == True:
##            y = y + 1
##        if smooth_movement3 == True:
##            y2 = y2 - 1
##        if smooth_movement4 == True:
##            y2 = y2 + 1
##        if y2 <= 0:        # These are the if conditions checking for the boundary conditions
##            y2 = 0
##        if y2 >= 450:
##            y2 = 450
##        if y <= 0:
##            y = 0
##        if y >= 450:
##            y = 450
##        if x3 >= 600:    # Condition for the circle
##            x3 = 300
##            score_1 = score_1 + 1
##        if x3 + 30 == x2 and y3 >= y2 and y3 <= y2 + 150:    # This is to check if the ball had hit the right paddles
##            reverse_movement = True                          # This condition is used to decide how the circle moves
##        if reverse_movement == True:
##            x3 = x3 - 1
##        elif reverse_movement == False:                      
##            x3 = x3 + 1
##        if x3 <= 0:      # Another if condition for the circle
##            x3 = 300
##            score_2 = score_2 + 1
##        if x3 - 30 == x + 20 and y3 >= y and y3 <= y + 150:   # This is the condition to check if the ball had hit the left paddle
##            reverse_movement = False
##            if y >= 450 and y <= 600:
##                vertical_movement = True
##            if y >= 0 and y <= 450:
##                vertical_movement = False
##        if vertical_movement == True:
##            y3 = y3 - 1
##        elif vertical_movement == False:
##            y3 = y3 + 1
##        if y3 >= 600:
##            vertical_movement = True
##        if y3 <= 0:
##            vertical_movement = False
##        if score_1 == 5:
##            text('Red team wins',300,300,30,color1)
##            pygame.display.update()
##            break
##        if score_2 == 5:
##            text('Green team wins',300,300,30,color2)
##            pygame.display.update()
##            break
##        for event in pygame.event.get():
##            if event.type == pygame.KEYDOWN:
##                if event.key == K_w:
##                    smooth_movement1 = True
##                elif event.key == K_s:
##                    smooth_movement2 = True
##                elif event.key == K_UP:
##                    smooth_movement3 = True
##                elif event.key == K_DOWN:
##                    smooth_movement4 = True
##            if event.type == pygame.KEYUP:
##                if event.key == K_w:
##                    smooth_movement1 = False
##                elif event.key == K_s:
##                    smooth_movement2 = False
##                elif event.key == K_UP:
##                    smooth_movement3 = False
##                elif event.key == K_DOWN:
##                    smooth_movement4 = False
##pong()
##while True:
##    if event.type == pygame.QUIT:
##        pygame.quit()
##        exit()
##    pygame.display.update()

##import pygame
##from pygame.locals import *
##pygame.init()
##screen = pygame.display.set_mode((600,600))
##Red = (255,0,0)
##Green = (0,255,0)
##Blue = (0,0,255)
##Black = (0,0,0)
##Yellow = (255,255,0)
##Pink = (255,192,203)
##Orange = (255,128,0)
##Brown = (128,0,0)
##Dark_Green = (38,153,84)
##Gold = (255,247,138)
##pygame.display.set_caption("Testing Game")
##def text(textmessage,x,y,size,color):
##    fontobject = pygame.font.Font("SourceSansPro-Black.ttf",size)
##    messageobject = fontobject.render(textmessage,True,color)
##    screen.blit(messageobject,(x,y))
##def pong():
##    screen = pygame.display.set_mode((600,600))
##    color1 = (255,0,0)
##    color2 = (0,255,0)
##    color3 = (0,0,255)
##    color4 = (0,0,0)
##    x = 0
##    y = 50         # X and Y for the Red Rectangle
##    x2 = 580
##    y2 = 50      # X and Y Green Rectangle
##    x3 = 300
##    y3 = 300      # X and Y for the Circle
##    smooth_movement1 = False   # This is to make the objects move smoothly
##    smooth_movement2 = False
##    smooth_movement3 = False
##    smooth_movement4 = False
##    reverse_movement = False     # This variable is used to program the reverse movement of the circle
##    vertical_movement = False
##    score_1 = 0
##    score_2 = 0
##    pygame.display.set_caption("Testing Game")
##    def text(textmessage,x,y,size,color):
##        fontobject = pygame.font.Font("SourceSansPro-Black.ttf",size)
##        messageobject = fontobject.render(textmessage,True,color)
##        screen.blit(messageobject,(x,y))
##    clock = pygame.time.Clock()
##    while True:
##        screen.fill(color4)
##        pygame.draw.rect(screen, color1, (x,y,20,150), 0)
##        pygame.draw.rect(screen, color2, (x2,y2,20,150), 0)
##        pygame.draw.circle(screen, color3, (x3,y3), 30, 0)
##        clock.tick(180)
##        text("Red team's score is: " + str(score_1),20,10,20,color1)
##        text("Green team's score is: " + str(score_2),350,10,20,color2)
##        if smooth_movement1 == True:    # These are if conditions checking for the smooth movement variable for the paddles
##            y = y - 1
##        if smooth_movement2 == True:
##            y = y + 1
##        if smooth_movement3 == True:
##            y2 = y2 - 1
##        if smooth_movement4 == True:
##            y2 = y2 + 1
##        if y2 <= 0:        # These are the if conditions checking for the boundary conditions
##            y2 = 0
##        if y2 >= 450:
##            y2 = 450
##        if y <= 0:
##            y = 0
##        if y >= 450:
##            y = 450
##        if x3 >= 600:    # Condition for the circle
##            x3 = 300
##            score_1 = score_1 + 1
##        if x3 + 30 == x2 and y3 >= y2 and y3 <= y2 + 150:    # This is to check if the ball had hit the right paddles
##            reverse_movement = True                          # This condition is used to decide how the circle moves
##        if reverse_movement == True:
##            x3 = x3 - 1
##        elif reverse_movement == False:                      
##            x3 = x3 + 1
##        if x3 <= 0:      # Another if condition for the circle
##            x3 = 300
##            score_2 = score_2 + 1
##        if x3 - 30 == x + 20 and y3 >= y and y3 <= y + 150:   # This is the condition to check if the ball had hit the left paddle
##            reverse_movement = False
##            if y >= 450 and y <= 600:
##                vertical_movement = True
##            if y >= 0 and y <= 450:
##                vertical_movement = False
##        if vertical_movement == True:
##            y3 = y3 - 1
##        elif vertical_movement == False:
##            y3 = y3 + 1
##        if y3 >= 600:
##            vertical_movement = True
##        if y3 <= 0:
##            vertical_movement = False
##        if score_1 == 5:
##            text('Red team wins',300,300,30,color1)
##            pygame.display.update()
##            break
##        if score_2 == 5:
##            text('Green team wins',300,300,30,color2)
##            pygame.display.update()
##            break
##        for event in pygame.event.get():
##            if event.type == pygame.KEYDOWN:
##                if event.key == K_w:
##                    smooth_movement1 = True
##                elif event.key == K_s:
##                    smooth_movement2 = True
##                elif event.key == K_UP:
##                    smooth_movement3 = True
##                elif event.key == K_DOWN:
##                    smooth_movement4 = True
##            if event.type == pygame.KEYUP:
##                if event.key == K_w:
##                    smooth_movement1 = False
##                elif event.key == K_s:
##                    smooth_movement2 = False
##                elif event.key == K_UP:
##                    smooth_movement3 = False
##                elif event.key == K_DOWN:
##                    smooth_movement4 = False
##while True:
##    pong()
##    for event in pygame.event.get():
##        if event.type == pygame.QUIT:
##            pygame.quit()
##            exit()
##    pygame.display.update()

import pygame
from pygame.locals import *
pygame.init()
screen = pygame.display.set_mode((600,600))
color1 = (255,0,0)
color2 = (0,255,0)
color3 = (0,0,255)
color4 = (0,0,0)
x = 0
y = 50         # X and Y for the Red Rectangle
x2 = 580
y2 = 50      # X and Y Green Rectangle
x3 = 300
y3 = 300      # X and Y for the Circle
smooth_movement1 = False   # This is to make the objects move smoothly
smooth_movement2 = False
smooth_movement3 = False
smooth_movement4 = False
reverse_movement = False     # This variable is used to program the reverse movement of the circle
vertical_movement = False
score_1 = 0
score_2 = 0
pygame.display.set_caption("Testing Game")
def text(textmessage,x,y,size,color):
    fontobject = pygame.font.Font("SourceSansPro-Black.ttf",size)
    messageobject = fontobject.render(textmessage,True,color)
    screen.blit(messageobject,(x,y))
clock = pygame.time.Clock()
while True:
    screen.fill(color4)
    pygame.draw.rect(screen, color1, (x,y,20,150), 0)
    pygame.draw.rect(screen, color2, (x2,y2,20,150), 0)
    pygame.draw.circle(screen, color3, (x3,y3), 30, 0)
    clock.tick(180)
    text("Red team's score is: " + str(score_1),20,10,20,color1)
    text("Green team's score is: " + str(score_2),350,10,20,color2)
    if smooth_movement1 == True:    # These are if conditions checking for the smooth movement variable for the paddles
        y = y - 1
    if smooth_movement2 == True:
        y = y + 1
    if smooth_movement3 == True:
        y2 = y2 - 1
    if smooth_movement4 == True:
        y2 = y2 + 1
    if y2 <= 0:        # These are the if conditions checking for the boundary conditions
        y2 = 0
    if y2 >= 450:
        y2 = 450
    if y <= 0:
        y = 0
    if y >= 450:
        y = 450
    if x3 >= 600:    # Condition for the circle
        x3 = 300
        score_1 = score_1 + 1
    if x3 + 30 == x2 and y3 >= y2 and y3 <= y2 + 150:    # This is to check if the ball had hit the right paddles
        reverse_movement = True                          # This condition is used to decide how the circle moves
    if reverse_movement == True:
        x3 = x3 - 1
    elif reverse_movement == False:                      
        x3 = x3 + 1
    if x3 <= 0:      # Another if condition for the circle
        x3 = 300
        score_2 = score_2 + 1
    if x3 - 30 == x + 20 and y3 >= y and y3 <= y + 150:   # This is the condition to check if the ball had hit the left paddle
        reverse_movement = False
        if y >= 450 and y <= 600:
            vertical_movement = True
        if y >= 0 and y <= 450:
            vertical_movement = False
    if vertical_movement == True:
        y3 = y3 - 1
    elif vertical_movement == False:
        y3 = y3 + 1
    if y3 >= 600:
        vertical_movement = True
    if y3 <= 0:
        vertical_movement = False
    if score_1 == 5:
        text('Red team wins',300,300,30,color1)
        pygame.display.update()
        break
    if score_2 == 5:
        text('Green team wins',300,300,30,color2)
        pygame.display.update()
        break
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == K_w:
                smooth_movement1 = True
            elif event.key == K_s:
                smooth_movement2 = True
            elif event.key == K_UP:
                smooth_movement3 = True
            elif event.key == K_DOWN:
                smooth_movement4 = True
        if event.type == pygame.KEYUP:
            if event.key == K_w:
                smooth_movement1 = False
            elif event.key == K_s:
                smooth_movement2 = False
            elif event.key == K_UP:
                smooth_movement3 = False
            elif event.key == K_DOWN:
                smooth_movement4 = False
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    pygame.display.update()
