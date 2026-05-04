from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.clock import Clock

# Import necessary libraries for graphs and data persistence
import json
import os

DATA_FILE = 'data.json'

# Load or initialize data
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {"expenses": [], "savings": []}

# Save data to local storage
def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f)

class SplashScreen(Screen):
    def on_enter(self):
        self.add_widget(Label(text="Welcome to Financial Tracker!"))
        Clock.schedule_once(self.go_to_main, 2)  # wait 2 seconds before transition

    def go_to_main(self, dt):
        self.manager.current = 'main'

class MainScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(Label(text="Main Financial Dashboard"))
        # Add functionality here for graphs and balance tracking
        self.add_widget(layout)

class FinancialApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(SplashScreen(name='splash'))
        sm.add_widget(MainScreen(name='main'))
        return sm

if __name__ == '__main__':
    FinancialApp().run()