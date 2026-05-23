import pygame as pg
import props.states as states
from random import randint
from sys import exit

class Game:
    def __init__(self):
        pg.init()

        # Screen Attributes
        self.WD, self.H = 800, 600
        self.screen = pg.display.set_mode((self.WD, self.H))
        self.clock = pg.time.Clock()

        # Display
        pg.display.set_caption("CarDash")
        pg.display.set_icon(pg.image.load("./assets/icon.png"))

        # Game State
        self.states = {
            "menu": states.InitState,
            "play": states.PlayState,
            "gameover": states.GameOverState
        }
        self.curState = self.states["play"](self)

    def draw(self,prop):
        pass

    def change_state(self, state_name):
        self.curState = self.states[state_name](self)

    def main_loop(self):
        while True:
            self.clock.tick(60)
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    pg.quit()
                    exit()
                self.curState.handleEvent(event)
            key=pg.key.get_pressed()
            self.curState.handleKeyPress(key)
            self.curState.movement_logic()
            self.curState.win_display()
            pg.display.update()


def main():
    game= Game()
    game.main_loop()



if __name__ == "__main__":
    main()