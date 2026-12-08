"""Two-player Turtle Pong practice."""

import turtle
from game import Game


class Pong:
    def __init__(self):
        self.game = Game()
        self.screen = turtle.Screen()
        self.screen.title('Pong - Turtle')
        self.screen.setup(width=800, height=600)
        self.screen.bgcolor('#10325b')
        self.screen.tracer(0)
        self.running = True
        self.left = self.paddle(-350)
        self.right = self.paddle(350)
        self.ball = turtle.Turtle()
        self.ball.shape('circle')
        self.ball.color('white')
        self.ball.penup()
        divider = turtle.Turtle(visible=False)
        divider.color('white')
        divider.penup()
        divider.goto(0, -300)
        divider.pendown()
        divider.goto(0, 300)
        self.score = turtle.Turtle(visible=False)
        self.score.color('white')
        self.score.penup()
        self.score.goto(0, 255)
        self.show_score()
        for key, side, delta in [('w', 'left', 20), ('s', 'left', -20),
                                 ('Up', 'right', 20), ('Down', 'right', -20)]:
            self.screen.onkeypress(lambda s=side, d=delta: self.game.move_paddle(s, d), key)
        self.screen.listen()
        self.screen.getcanvas().winfo_toplevel().protocol('WM_DELETE_WINDOW', self.close)

    @staticmethod
    def paddle(x):
        player = turtle.Turtle()
        player.shape('square')
        player.color('white')
        player.shapesize(stretch_wid=5, stretch_len=1)
        player.penup()
        player.goto(x, 0)
        return player

    def show_score(self):
        self.score.clear()
        self.score.write(f'Jugador 1: {self.game.left_score}        Jugador 2: {self.game.right_score}',
                         align='center', font=('Courier', 18, 'normal'))

    def tick(self):
        if not self.running:
            return
        previous = (self.game.left_score, self.game.right_score)
        self.game.step()
        self.left.sety(self.game.left_y)
        self.right.sety(self.game.right_y)
        self.ball.goto(self.game.ball_x, self.game.ball_y)
        if previous != (self.game.left_score, self.game.right_score):
            self.show_score()
        self.screen.update()
        self.screen.ontimer(self.tick, 16)

    def close(self):
        self.running = False
        self.screen.bye()


def main():
    game = Pong()
    game.tick()
    turtle.mainloop()


if __name__ == '__main__':
    main()
