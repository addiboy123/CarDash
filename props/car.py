import pygame as pg
from collections import deque

# Player Car
class Car:
    def __init__(self,game,traffic):
        self.game=game
        self.traffic=traffic
        self.x=(self.traffic.lanes[1][0]+self.traffic.lanes[1][1])//2
        self.y=self.game.H-100
        self.width=60
        self.height=110
        self.speed=5
        self.image=pg.transform.scale(pg.image.load("./assets/main_car.png"),(self.width,self.height))
    def movement_logic(self):
        pass
    def handleKeyPress(self,key):
        if key[pg.K_LEFT] and self.x-self.width//2>self.traffic.left_boundary:
            self.x-=self.speed
        if key[pg.K_RIGHT] and self.x+self.width//2<self.traffic.right_boundary:
            self.x+=self.speed
        if key[pg.K_UP] and self.y-self.height//2>0:
            self.y-=self.speed
        if key[pg.K_DOWN] and self.y+self.height//2<self.game.H:
            self.y+=self.speed
            
    def get_rect(self):
        return pg.Rect(self.x-self.width//2,self.y-self.height//2,self.width,self.height)
    
    def render(self,screen):
        screen.blit(self.image,(self.x-self.width//2,self.y-self.height//2))


# Traffic Cars
class TrafficCars:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        self.image=None
        self.ht=None
        self.wt=None
        self.speed= 3
    
    def get_rect(self):
        return pg.Rect(self.x-self.wt//2,self.y-self.ht//2,self.wt,self.ht)

    def render(self,screen):
        screen.blit(self.image,(self.x-self.wt//2,self.y-self.ht//2))
    

class YellowCar(TrafficCars):
    def __init__(self,x,y):
        super().__init__(x,y)
        self.wt=60
        self.ht=100
        self.x+=5
        # self.speed=1
        self.image=pg.transform.flip(pg.transform.scale(pg.image.load("./assets/yellow_car.png"),(self.wt,self.ht)), False, True)
class CopCar(TrafficCars):
    def __init__(self,x,y):
        super().__init__(x,y)
        self.wt=60
        self.ht=110
        self.x+=5
        # self.speed=2
        self.image=pg.transform.scale(pg.image.load("./assets/cop_car.png"),(self.wt,self.ht))
class Truck(TrafficCars):
    def __init__(self,x,y):
        super().__init__(x,y)
        self.wt=80
        self.ht=170
        # self.x-=20
        # self.speed=3
        self.image=pg.transform.scale(pg.transform.rotate(pg.image.load("./assets/truck.png"), 90), (self.wt, self.ht))


class Cone_obstacle:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        self.speed=3
        self.wt=40
        self.ht=40
        self.image=pg.transform.scale(pg.image.load("./assets/cone.png"),(self.wt,self.ht))
    
    def get_rect(self):
        return pg.Rect(self.x-self.wt//2,self.y-self.ht//2,self.wt,self.ht)

    def render(self,screen):
        screen.blit(self.image,(self.x-self.wt//2,self.y-self.ht//2))