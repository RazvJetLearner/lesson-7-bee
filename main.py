import pgzrun
from random import randint

WIDTH = 1000
HEIGHT = 1000

score = 0
game_over = False

bee = Actor('bee')
bee.pos = 100,100

flower = Actor("flower")
flower.pos = 200,200

def draw():
    screen.blit("background", (0,0))
    flower.draw()
    bee.draw()
    screen.draw.text('score:'+ str(score), color="black", topleft=(10,10))

    if game_over:
        screen.fill("pink")
        screen.draw.rext("time is up, your score is:" +str(score), midtop=(WIDTH/2,10))
        fontsize=40, color=('red')

def place flower():
    flower.x = randint(70, (WIDTH-70))
    flower.y = randint(70, (HEIGHT-70))
