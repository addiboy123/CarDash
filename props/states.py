from abc import abstractmethod
from collections import deque
from props.road_traffic import Traffic
from props.car import Car,YellowCar,CopCar,Truck

import pygame as pg
pg.font.init()

# Fonts
class Font:
    def __init__(self,name,size):
        self.font=pg.font.SysFont(name,size)

    def render(self,text,color):
        return self.font.render(text,True,color)



# States
class State:
    def __init__(self,game):
        self.game=game

    @abstractmethod
    def handleEvent(self, event):
        pass
    @abstractmethod
    def handleKeyPress(self, key):
        pass
    @abstractmethod
    def win_display(self):
        pass
    @abstractmethod
    def movement_logic(self):
        pass

class InitState(State):
    def __init__(self,game):
        super().__init__(game)
        font=Font("Arial",50)
        self.text=font.render("Press Space to Start",(255,255,255))
        
    def handleEvent(self, event):
        if event.type == pg.KEYDOWN and event.key == pg.K_SPACE:
            self.game.change_state("play")
    def movement_logic(self):
        pass
    def win_display(self):
        self.game.screen.fill((107, 114, 117))
        self.game.screen.blit(self.text,(self.game.WD//2-self.text.get_width()//2,self.game.H//2-self.text.get_height()//2))



class PlayState(State):
    def __init__(self,game):
        super().__init__(game)
        self.traffic=Traffic(self.game)
        self.game.car=Car(self.game,self.traffic)
        self.font=Font("Arial",50)
        self.start_time=pg.time.get_ticks()
        self._last_score_seconds = 0
    
    def handleKeyPress(self, key):
        self.game.car.handleKeyPress(key)
        
    def movement_logic(self):
        self.traffic.movement_logic()
        self.game.car.movement_logic()

        # increase difficulty every 10 seconds
        seconds = self.calc_score() // 10_000
        if seconds > self._last_score_seconds and seconds > 0 and self.traffic.spawn_interval > 200:
            self.traffic.spawn_interval -= 50
            self._last_score_seconds = seconds

    def calc_score(self):
        return (pg.time.get_ticks()-self.start_time)
    def win_display(self):
        self.game.screen.fill((0, 0, 0))
        self.game.screen.blit(pg.transform.scale(pg.image.load("./assets/Water_bg.jpg"), (self.game.WD, self.game.H))
            , (0, 0))
        self.traffic.render(self.game.screen)
        # pg.draw.rect(self.game.screen, (255, 0, 0), self.game.car.get_rect())
        self.game.car.render(self.game.screen)

        self.game.screen.blit(self.font.render(f"Score: {self.calc_score()//1000}", (0, 0, 0)), (2, 10))
        # self.game.screen.blit(self.font.render(f"Spawn Interval: {self.traffic.spawn_interval}", (0, 0, 0)), (2, 100))
        



class GameOverState(State):
    def __init__(self,game):
        super().__init__(game)
        font=Font("Arial",50)
        self.text=font.render("Game Over",(255,255,255))
        self.text2=font.render("Press Space to Restart",(255,255,255))
    
    def handleEvent(self, event):
        if event.type == pg.KEYDOWN and event.key == pg.K_SPACE:
            self.game.change_state("menu")

    def win_display(self):
        self.game.screen.fill((255, 0, 0))
        self.game.screen.blit(self.text,(self.game.WD//2-self.text.get_width()//2,self.game.H//2-self.text.get_height()-40))
        self.game.screen.blit(self.text2,(self.game.WD//2-self.text2.get_width()//2,self.game.H//2+self.text.get_height()-50))
