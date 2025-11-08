import pygame
import random
import simpleGE


class Instructions(simpleGE.Scene):
    def __init__(self, score=0):
        super().__init__()
        self.setImage("campus.png")
        self.response = "Play"

        self.instructions = simpleGE.MultiLabel()
        self.instructions.textLines = [
            "Catch the Cash",
            "Use Arrow Keys to move Charlie in all directions.",
            "Catch falling coins to score points.",
            "You have 10 seconds per round."
        ]
        self.instructions.center = (320, 220)
        self.instructions.size = (520, 240)

        self.lblScore = simpleGE.Label()
        self.lblScore.text = f"Last score: {score}"
        self.lblScore.center = (320, 360)

        self.btnPlay = simpleGE.Button()
        self.btnPlay.text = "Play"
        self.btnPlay.center = (200, 420)

        self.btnQuit = simpleGE.Button()
        self.btnQuit.text = "Quit"
        self.btnQuit.center = (440, 420)

        self.sprites = [self.instructions, self.lblScore, self.btnPlay, self.btnQuit]

    def process(self):
        if self.btnQuit.clicked:
            self.response = "Quit"
            self.stop()
        if self.btnPlay.clicked:
            self.response = "Play"
            self.stop()


class Charlie(simpleGE.Sprite):
    def __init__(self, scene):
        super().__init__(scene)
        self.setImage("charlie.png")
        self.center = (320, 420)
        self.moveSpeed = 5

    def process(self):
        if self.isKeyPressed(pygame.K_LEFT):
            self.x -= self.moveSpeed
        if self.isKeyPressed(pygame.K_RIGHT):
            self.x += self.moveSpeed
        if self.isKeyPressed(pygame.K_UP):
            self.y -= self.moveSpeed
        if self.isKeyPressed(pygame.K_DOWN):
            self.y += self.moveSpeed
        if self.left < 0:
            self.left = 0
        if self.right > 640:
            self.right = 640
        if self.top < 0:
            self.top = 0
        if self.bottom > 480:
            self.bottom = 480


class Coin(simpleGE.Sprite):
    def __init__(self, scene):
        super().__init__(scene)
        self.setImage("coin.png")
        self.reset()

    def reset(self):
        self.y = -20
        self.x = random.randint(20, 620)
        self.dy = random.randint(2, 4)

    def process(self):
        self.y += self.dy
        if self.top > 480:
            self.reset()


class LblScore(simpleGE.Label):
    def __init__(self, scene):
        super().__init__()
        self.center = (100, 30)

    def process(self):
        self.text = "Score: " + str(self.scene.score)


class LblTime(simpleGE.Label):
    def __init__(self, scene):
        super().__init__()
        self.center = (540, 30)

    def process(self):
        time_left = int(self.scene.timer.getTimeLeft())
        if time_left < 0:
            time_left = 0
        self.text = "Time: " + str(time_left)


class Game(simpleGE.Scene):
    def __init__(self):
        super().__init__()
        self.setImage("campus.png")

        self.timer = simpleGE.Timer()
        self.timer.totalTime = 10
        self.score = 0
        self.sndCoin = simpleGE.Sound("pickupCoin.wav")
        self.sndCoin.sound.set_volume(0.2)

        self.charlie = Charlie(self)
        self.coins = [Coin(self) for _ in range(5)]
        self.lblScore = LblScore(self)
        self.lblTime = LblTime(self)

        self.sprites = [self.charlie, *self.coins, self.lblScore, self.lblTime]

    def process(self):
        for c in self.coins:
            if c.collidesWith(self.charlie):
                self.sndCoin.play()
                c.reset()
                self.score += 1

        if self.timer.getTimeLeft() <= 0:
            self.stop()


def main():
    keepGoing = True
    lastScore = 0

    while keepGoing:
        ins = Instructions(lastScore)
        ins.start()

        if ins.response == "Play":
            g = Game()
            g.start()
            lastScore = g.score
        else:
            keepGoing = False


if __name__ == "__main__":
    main()