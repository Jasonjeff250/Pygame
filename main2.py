#a program to create a pygame window
import pygame
#initialize pygame
pygame.init()
#setup the pygame window
screen= pygame.display.set_mode((400,500))#width and height
#load the images
background=pygame.image.load("background.png")
sprite=pygame.image.load("sprite.png")
#sprite position
x=150
y=200
#display the screen until the user presses close
done=False
while not done:
    #clear the event queue
    for event in pygame.event.get():
        #is the event quit
        if event.type==pygame.QUIT:
            done=True
            #CLOSE PYGAME
            pygame.quit()
    #draw background
    screen.blit(background,(0,0))
    #draw the sprite
    screen.blit(sprite,(x,y))
    #make the changes visible
    pygame.display.flip()
