"""Simple game state for a two-player Pong exercise."""

from dataclasses import dataclass


@dataclass
class Game:
    ball_x: float = 0
    ball_y: float = 0
    velocity_x: float = 5
    velocity_y: float = 4
    left_y: float = 0
    right_y: float = 0
    left_score: int = 0
    right_score: int = 0

    def move_paddle(self, side, delta):
        if side not in ('left', 'right'):
            raise ValueError('Unknown paddle')
        name = f'{side}_y'
        setattr(self, name, max(-240, min(240, getattr(self, name) + delta)))

    def step(self):
        old_x = self.ball_x
        self.ball_x += self.velocity_x
        self.ball_y += self.velocity_y
        if self.ball_y >= 290 and self.velocity_y > 0:
            self.ball_y, self.velocity_y = 290, -self.velocity_y
        elif self.ball_y <= -290 and self.velocity_y < 0:
            self.ball_y, self.velocity_y = -290, -self.velocity_y

        if self.velocity_x > 0 and old_x < 340 <= self.ball_x and abs(self.ball_y - self.right_y) <= 60:
            self.ball_x, self.velocity_x = 340, -self.velocity_x
        elif self.velocity_x < 0 and old_x > -340 >= self.ball_x and abs(self.ball_y - self.left_y) <= 60:
            self.ball_x, self.velocity_x = -340, -self.velocity_x

        if self.ball_x >= 390:
            self.left_score += 1
            self.ball_x = self.ball_y = 0
            self.velocity_x = -abs(self.velocity_x)
        elif self.ball_x <= -390:
            self.right_score += 1
            self.ball_x = self.ball_y = 0
            self.velocity_x = abs(self.velocity_x)
