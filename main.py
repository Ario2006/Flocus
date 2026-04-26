from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.core.window import Window
from KivyOnTop import register_topmost
from kivy.properties import StringProperty, Clock
from kivy.config import Config

class Stopwatch(AnchorLayout):
    sec_timer = StringProperty("00")
    min_timer = StringProperty("00")
    hour_timer = StringProperty("00")
    count = 0
    block = StringProperty("y")

    def block_click(self, widget):
        if widget.state == "down":
            self.block = str("top")
        else: self.block = str("y")

    def start_watch(self, dt):
        if self.count == 1:
            self.sec_timer = str(int(self.sec_timer) + 1)
            if len(self.sec_timer) == 1:
                self.sec_timer = str(0) + self.sec_timer
            if len(self.min_timer) == 1:
                self.min_timer = str(0) + self.min_timer
            if len(self.hour_timer) == 1:
                self.hour_timer = str(0) + self.hour_timer
            if self.sec_timer == str(60):
                self.sec_timer = str(00)
                self.min_timer = str(int(self.min_timer) + 1)
            if self.min_timer == str(60):
                self.min_timer = str(00)
                self.hour_timer = str(int(self.hour_timer) + 1)
        else: return False

    def switch_active(self, widget):
        if widget.active == True:
            Window.fullscreen = "auto"
            register_topmost(Window, title = "Flock")
            self.count = 1
            print("started")
            Clock.schedule_interval(self.start_watch, 1)
        else:
            Window.fullscreen = False
            print("stopped")
            self.count = 0

class FlockApp(App):
    def build(self):
        self.icon = "images/icon.png"
        register_topmost(Window, title = "Flock")
        Window.fullscreen = "auto"
        Config.set('kivy', 'exit_on_escape', '0')

if __name__ == "__main__":
    FlockApp().run()