import arcade
import random

SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 400
SCREEN_TITLE = "Car racing"


class MyGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.WHITE)
        self.cars = arcade.SpriteList()
        self.rects = []
        self.start = False

    def setup(self):
        """Настройка игры"""
        self.cars = arcade.SpriteList()
        self.rects = []
        self.start = False

        colors = [
            arcade.color.YELLOW_ORANGE,
            arcade.color.RED,
            arcade.color.GREEN,
            arcade.color.BLUE,
        ]

        for i in range(4):
            car = arcade.Sprite(f"images/cars/car{i + 1}.png", scale=0.5)
            car.right = 300
            car.bottom = i * 100
            car.speed = random.randint(10, 20)
            car.finish_color = colors[i]
            car.finished = False
            self.cars.append(car)

    def on_draw(self):
        self.clear()
        self.cars.draw()
        for rect, color in self.rects:
            arcade.draw_rect_filled(rect, color)

    def on_update(self, delta_time: float):
        """Обновление состояния игры"""
        if not self.start:
            return

        for i, car in enumerate(self.cars):
            if car.finished:
                continue

            if car.right < self.width:
                accel = random.randint(10, 20)
                car.right += car.speed + accel * delta_time
                if car.right >= self.width:
                    car.right = self.width
                    car.finished = True
                    finish_rect = arcade.rect.XYWH(
                        self.width - 5,
                        50 + 100 * i,
                        10,
                        100,
                    )
                    self.rects.append((finish_rect, car.finish_color))

    def on_key_press(self, symbol: int, modifiers: int):
        """Обработка нажатия на клавишу"""
        if symbol == arcade.key.SPACE:
            self.start = True


def setup_game(width=1200, height=400, title="Car racing"):
    game = MyGame(width, height, title)
    game.setup()
    return game


def main():
    setup_game()
    arcade.run()


if __name__ == "__main__":
    main()
