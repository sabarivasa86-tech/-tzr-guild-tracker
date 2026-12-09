from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.progressbar import ProgressBar
from kivy.core.window import Window

TOTAL_GOAL = 20000
MATCH_GOAL = 500

class TZRApp(App):
    def build(self):
        Window.clearcolor = (0.035, 0.045, 0.08, 1)
        root = BoxLayout(orientation="vertical", padding=20, spacing=10)
        root.add_widget(Label(text="[b]TZR GUILD[/b]", markup=True, font_size="29sp",
                              color=(0.2, 0.85, 1, 1), size_hint_y=None, height=52))
        root.add_widget(Label(text="INDIA SERVER  •  SOLO PLAYER", font_size="13sp",
                              color=(0.72, 0.82, 0.94, 1), size_hint_y=None, height=26))
        self.total_label = Label(text=f"TOTAL GLORY: 0 / {TOTAL_GOAL:,}",
                                 font_size="18sp", color=(1,1,1,1), size_hint_y=None, height=38)
        root.add_widget(self.total_label)
        self.total_bar = ProgressBar(max=TOTAL_GOAL, value=0, size_hint_y=None, height=16)
        root.add_widget(self.total_bar)
        root.add_widget(Label(text="Glory earned in this match (goal: 500+)",
                              font_size="14sp", color=(0.8,0.86,0.95,1),
                              size_hint_y=None, height=28))
        self.match_input = TextInput(text="0", multiline=False, input_filter="int",
                                     halign="center", font_size="18sp",
                                     size_hint_y=None, height=46)
        root.add_widget(self.match_input)
        add = Button(text="SAVE MATCH RESULT", size_hint_y=None, height=52,
                     background_normal="", background_color=(0.05,0.42,0.62,1))
        add.bind(on_release=self.save_match)
        root.add_widget(add)
        self.match_label = Label(text="LAST MATCH: —", font_size="15sp",
                                 color=(1,1,1,1), size_hint_y=None, height=32)
        root.add_widget(self.match_label)
        self.status = Label(text="Enter your result after each match.",
                            font_size="13sp", color=(0.65,0.8,0.9,1))
        root.add_widget(self.status)
        reset = Button(text="RESET TRACKER", size_hint_y=None, height=44,
                       background_normal="", background_color=(0.25,0.2,0.28,1))
        reset.bind(on_release=self.reset_tracker)
        root.add_widget(reset)
        root.add_widget(Label(text="Manual tracker only • No game automation",
                              font_size="11sp", color=(0.55,0.62,0.74,1),
                              size_hint_y=None, height=24))
        self.total = 0
        self.matches = 0
        return root

    def save_match(self, *_):
        try:
            points = max(0, int(self.match_input.text or "0"))
        except ValueError:
            self.status.text = "Please enter a valid whole number."
            return
        self.matches += 1
        self.total += points
        self.total_label.text = f"TOTAL GLORY: {self.total:,} / {TOTAL_GOAL:,}"
        self.total_bar.value = min(self.total, TOTAL_GOAL)
        self.match_label.text = f"LAST MATCH: {points:,} Glory"
        if points >= MATCH_GOAL:
            self.status.text = f"Match {self.matches}: 500+ goal reached!"
        else:
            self.status.text = f"Match {self.matches}: {MATCH_GOAL-points:,} more needed for 500."
        self.match_input.text = "0"

    def reset_tracker(self, *_):
        self.total = 0
        self.matches = 0
        self.total_label.text = f"TOTAL GLORY: 0 / {TOTAL_GOAL:,}"
        self.total_bar.value = 0
        self.match_label.text = "LAST MATCH: —"
        self.status.text = "Tracker reset. Enter your next match result."

if __name__ == "__main__":
    TZRApp().run()
