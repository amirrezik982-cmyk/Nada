from kivy.app import App
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle
from kivy.core.text import Label as CoreLabel
from kivy.core.window import Window
from kivy.clock import Clock
import math

class AnimatedHeart(Widget):
    def __init__(self, **kwargs):
        super(AnimatedHeart, self).__init__(**kwargs)
        self.angle = 0
        self.label = CoreLabel(text="I love you", font_size=35, bold=True)
        self.label.refresh()
        self.texture = self.label.texture
        Clock.schedule_interval(self.update, 1.0 / 60.0)

    def update(self, dt):
        self.angle += 0.8
        self.canvas.clear()
        with self.canvas:
            Color(1, 0.2, 0.5, 1)
            num_steps = 70
            center_x = Window.width / 2
            center_y = Window.height / 2
            scale = 30
            
            for i in range(num_steps):
                t = i * (2 * math.pi / num_steps) + math.radians(self.angle)
                x = 16 * math.sin(t)**3
                y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
                
                pos_x = (x * scale) + center_x - (self.texture.width / 2)
                pos_y = (y * scale) + center_y - (self.texture.height / 2)
                
                Rectangle(texture=self.texture, pos=(pos_x, pos_y), size=self.texture.size)

class LoveHeartApp(App):
    def build(self):
        Window.clearcolor = (0, 0, 0, 1)
        return AnimatedHeart()

if __name__ == '__main__':
    LoveHeartApp().run()
