import math

import arcade
from arcade import Text
from arcade.types import Color

from classes.blocks import Block
from classes.game import Game

class TetrisWindow(arcade.Window):
    SIZE_PER_PIXEL = 20
    OFFSET_LEFT = 20
    OFFSET_RIGHT = 20
    OFFSET_TOP = 20
    OFFSET_BOTTOM = 20

    def __init__(self):

        self.game : Game = Game()

        self.window_width : int = self.game.width * TetrisWindow.SIZE_PER_PIXEL + TetrisWindow.OFFSET_LEFT + TetrisWindow.OFFSET_RIGHT
        self.window_height : int = self.game.height * TetrisWindow.SIZE_PER_PIXEL + TetrisWindow.OFFSET_TOP + TetrisWindow.OFFSET_BOTTOM

        super().__init__(self.window_width, self.window_height, "Tetris")

        # ENTFERNEN
        self.status : int = 0

        arcade.set_background_color(arcade.color.LIGHT_GRAY)
        self.speed : int = 4
        self.update_speed()

        self.on_draw()
        self.draw(0)

    def update_speed(self):
        self.set_update_rate(1 / self.speed)

    def speed_up(self):
        self.speed += 1
        self.update_speed()

    def speed_down(self):
        self.speed = self.speed - 1 if self.speed > 1 else 1
        self.update_speed()

    def draw_field(self):
        arcade.draw_rect_filled(arcade.LBWH(TetrisWindow.OFFSET_LEFT, TetrisWindow.OFFSET_BOTTOM, self.game.width * TetrisWindow.SIZE_PER_PIXEL, self.game.height * TetrisWindow.SIZE_PER_PIXEL), arcade.color.BLACK)

    def draw_square(self, x : int, y : int, color_background : Color):
        x0 : int = x * TetrisWindow.SIZE_PER_PIXEL + TetrisWindow.OFFSET_LEFT
        y0 : int = self.game.height * TetrisWindow.SIZE_PER_PIXEL - (
                    y + 1) * TetrisWindow.SIZE_PER_PIXEL + TetrisWindow.OFFSET_BOTTOM

        color_border : Color = Color(max(0, color_background.r - 64), max(0, color_background.g - 64),
                             max(0, color_background.b - 64))
        arcade.draw_rect_filled(
            arcade.LBWH(x0, y0, TetrisWindow.SIZE_PER_PIXEL, TetrisWindow.SIZE_PER_PIXEL), color_background.rgb)
        arcade.draw_rect_outline(
            arcade.LBWH(x0 + 1, y0, TetrisWindow.SIZE_PER_PIXEL, TetrisWindow.SIZE_PER_PIXEL - 1),
            color_border.rgb)

    def draw_game_over(self):
        font_size : int = 24
        pos_y : int = math.floor( ( self.window_height - font_size ) / 2 )

        arcade.draw_rect_filled(arcade.LBWH(0, pos_y - 15, self.window_width, font_size + 2 * 15),
                                arcade.color.BLACK)
        arcade.draw_rect_outline(arcade.LBWH(-5, pos_y - 15, self.window_width + 10, font_size + 2 * 15),
                                arcade.color.WHITE)

        game_over_text : Text = arcade.Text("GAME OVER", 0, pos_y, arcade.color.WHITE, 24, width=self.window_width, align='center', bold=True)
        game_over_text.draw()

    # ENTFERNEN
    def draw_status(self):
        status_text : str = 'o'
        match self.status:
            case 0:
                status_text = '-'
            case 1:
                status_text = '\\'
            case 2:
                status_text = '|'
            case 3:
                status_text = '/'
        font_size : int = 10
        pos_y : int = math.floor( (self.SIZE_PER_PIXEL - font_size) / 2 )
        game_over_text : Text = arcade.Text(status_text, 0, pos_y, arcade.color.BLACK, font_size, width=self.SIZE_PER_PIXEL, align='center')
        game_over_text.draw()


    def on_draw(self):
        self.clear()

        self.draw_field()

        for y in range(0, len(self.game.grid)):
            for x in range(0, len(self.game.grid[y])):
                color = self.game.grid[y][x]
                if color is not None:
                    self.draw_square(x,y,color)

        if self.game.block is not None and self.game.block.shape:
            for y in range(0, len(self.game.block.shape)):
                for x in range(0, len(self.game.block.shape[y])):
                    if self.game.block.shape[y][x] and self.game.block.color:
                        self.draw_square( self.game.block.x + x, self.game.block.y + y, self.game.block.color )

        if self.game.game_over:
            self.draw_game_over()

        # ENTFERNEN
        self.draw_status()

    def on_update(self, delta_time):

        # ENTFERNEN
        self.status = ( self.status + 1 ) % 4

        # Spiel läuft
        if not self.game.game_over:

            # Block vorhanden
            if self.game.block is not None and self.game.block.shape:

                x : int = self.game.block.x
                y : int = self.game.block.y

                # Bewegen
                if self.game.check_movement(Game.Movement.MOVE_DOWN):
                    self.game.move(Game.Movement.MOVE_DOWN)
                # Hindernis -> Festsetzen
                else:
                    for dy in range(0, len(self.game.block.shape)):
                        for dx in range(0, len(self.game.block.shape[dy])):
                            if self.game.block.shape[dy][dx]:
                                self.game.grid[y+dy][x+dx] = self.game.block.color
                    self.game.block = None

            # Kein Block aktiv → Neuer Block
            else:
                self.game.block = Block.random_block()
                success : bool = self.game.init_block_position()

                if not success:
                    self.game.game_over = True

    def on_key_press(self, key, modifiers):
        # ENTFERNEN
        if key == arcade.key.PAGEUP:
            self.speed_up()
        # ENTFERNEN
        if key == arcade.key.PAGEDOWN:
            self.speed_down()

        # Beenden
        if key == arcade.key.ESCAPE:
            self.close()
        # Restart
        if key == arcade.key.DELETE or key == arcade.key.R:
            self.game.init_new_game()
            self.update_speed()

        # Rotate
        if key == arcade.key.UP or key == arcade.key.SPACE:
            if self.game.block is not None:
                pass #self.game.block.rotate()
        if key == arcade.key.DOWN or key == arcade.key.S:
            if self.game.check_movement(Game.Movement.MOVE_DOWN):
                self.game.move(Game.Movement.MOVE_DOWN)
                self.draw(0)
        if key == arcade.key.LEFT or key == arcade.key.A:
            if self.game.check_movement(Game.Movement.MOVE_LEFT):
                self.game.move(Game.Movement.MOVE_LEFT)
                self.draw(0)
        if key == arcade.key.RIGHT or key == arcade.key.D:
            if self.game.check_movement(Game.Movement.MOVE_RIGHT):
                self.game.move(Game.Movement.MOVE_RIGHT)
                self.draw(0)
