import pygame, random
pygame.init()
W,H=600, 600
screen=pygame.display.set_mode((W,H))

class Circle:
    def __init__(self,x,y,r,c):
        self.xp=x
        self.yp=y
        self.r=r
        self.c=c

    def draw(self):
        pygame.draw.circle(screen,self.c,(self.xp,self.yp),self.r)

circles=[]
for i in range(10):   
    x=random.randint(50,W-50)
    y=random.randint(50,H-50)
    r=random.randint(10,50)
    c=random.choice(["red","blue","green","yellow","purple","pink"])
    circles.append(Circle(x,y,r,c))


while 1:
    screen.fill("black") 
    
    for c in circles:
        c.draw()
    
    pygame.display.update()

