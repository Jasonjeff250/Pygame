#a program to create a pygame window
import pygame
#initialize pygame
pygame.init()
#setup the pygame window
screen= pygame.display.set_mode((400,500))#width and height
#display the screen until the user presses close
done=False
while not done:
    #clear the event queue
    for event in pygame.event.get():
        #is the event quit
        if event.type==pygame.QUIT:
            #CLOSE PYGAME
            pygame.quit()
    #make the changes visible
    pygame.display.flip()
