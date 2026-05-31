import pygame,time
pygame.init()
W,H=1920,1080
screen=pygame.display.set_mode((W,H))
pygame.display.set_caption("Rocket Race")
space=pygame.image.load("space.png")
space=pygame.transform.scale(space,(W,H))
bg=pygame.transform.scale(pygame.image.load("bg.png"),(2300,1500))
ironman=pygame.transform.scale(pygame.image.load("ironman.png"),(200,200))
soldier=pygame.transform.scale(pygame.image.load("soldier.png"),(200,200))





def draw(green,blue):
    screen.blit(space,(0,0))
    screen.blit(bg,(-100,-100))
    pygame.draw.rect(screen,"green",green)
    pygame.draw.rect(screen,"blue",blue)
    screen.blit(ironman,(blue.x-30,blue.y))
    screen.blit(soldier,(green.x-30,green.y))
    pygame.display.update()

def main():
    green=pygame.Rect(300,H/2,150,200)
    blue=pygame.Rect(W-400,H/2,150,200)
    while True:
        draw(green,blue)
        for e in pygame.event.get():
        # print(e)
            if e.type==pygame.QUIT:
                pygame.quit()
            if e.type==pygame.KEYDOWN:
                if e.key==pygame.K_UP:
                    pass
main()