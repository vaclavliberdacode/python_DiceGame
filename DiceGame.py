import pygame
import random

pygame.init()
pygame.font.init()
systemfont = pygame.font.SysFont("kokila", 50)
penize = 0
hodnotakostky = 1
mult = 1
upgrademult = 100

widht = 600
height = 600
screen = pygame.display.set_mode((widht, height))
pygame.display.set_caption("idle")
screen.fill((26, 34, 41))
systemtext = systemfont.render(("penize"), True, (255, 255, 255))
systemtextrect = systemtext.get_rect()
systemtextrect.center = (200, 15)

money = systemfont.render(str(penize), True, (255, 255, 255))
moneyrect = money.get_rect()
moneyrect.center = (10, 18)


buttontext = systemfont.render("mult:", True, (255, 255, 255))
buttontextrect = buttontext.get_rect()
buttontextrect.center = (50, 575)

multcounter = systemfont.render( str(mult), True, (255, 255, 255))
multcounterrect = multcounter.get_rect()
multcounterrect.center = (100 , 575)

costmult = systemfont.render( ("dalsi upgrade stoji" + str(upgrademult)), True, (255, 255, 255))
costmultrect = costmult.get_rect()
costmultrect.center = (100,535)

button = pygame.Rect(0, 550, 200, 200)
pygame.draw.rect(screen, (0, 255, 0), button)


kostka1 = pygame.image.load("assets/kostka1.png")
kostka2 = pygame.image.load("assets/kostka2.png")
kostka3 = pygame.image.load("assets/kostka3.png")
kostka4 = pygame.image.load("assets/kostka4.png")
kostka5 = pygame.image.load("assets/kostka5.png")
kostka6 = pygame.image.load("assets/kostka6.png")

kostkarect = kostka1.get_rect()
kostka = pygame.image.load("assets/kostka1.png")
kostkarect.center = (300,300)
go = True
while go:
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONUP:
           if button.collidepoint(event.pos):
               if upgrademult <= penize:
                    mult += 0.5
                    penize -= upgrademult
                    upgrademult *= 2
                    multcounter = systemfont.render(str(mult), True, (255, 255,255))

                    costmult = systemfont.render(("dalsi upgrade stoji" + str(upgrademult)), True, (255, 255, 255))


               else:
                    print("nemas na to")



           money = systemfont.render(str(penize), True, (255, 255, 255))
           screen.fill((26, 34, 41))
           hodnotakostky = random.randint(1, 6)
           if hodnotakostky == 1:
                kostka = pygame.image.load("assets/kostka1.png")
                penize += 1 * mult
           elif hodnotakostky == 2:
                kostka = pygame.image.load("assets/kostka2.png")
                penize += 2 * mult
           elif hodnotakostky == 3:
                kostka = pygame.image.load("assets/kostka3.png")
                penize += 3 * mult
           elif hodnotakostky == 4:
                kostka = pygame.image.load("assets/kostka4.png")
                penize += 4 * mult
           elif hodnotakostky == 5:
                kostka = pygame.image.load("assets/kostka5.png")
                penize += 5 * mult
           else:
                kostka = pygame.image.load("assets/kostka6.png")
                penize += 6 * mult



        if event.type == pygame.QUIT:
            go = False
    pygame.display.flip()
    screen.blit(kostka, kostkarect)
    screen.blit(money, moneyrect)
    screen.blit(systemtext, systemtextrect)
    screen.blit(buttontext, buttontextrect)

    pygame.draw.rect(screen, (0, 0, 0), button)
    screen.blit(buttontext, buttontextrect)
    screen.blit(multcounter, multcounterrect)
    screen.blit(costmult, costmultrect)
