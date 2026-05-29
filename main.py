from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

class CalculatorApp(App):
    def build(self):
        self.expression = ""
        layout = BoxLayout(orientation='vertical')
        self.screen = TextInput(text='0', readonly=True, font_size=55, halign='right')
        layout.add_widget(self.screen)
        buttons = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['C', '0', '=', '+']
        ]
        for row in buttons:
            h_layout = BoxLayout()
            for label in row:
                button = Button(text=label, on_press=self.on_button_press)
                h_layout.add_widget(button)
            layout.add_widget(h_layout)
        return layout

    def on_button_press(self, instance):
        current = self.screen.text
        text = instance.text
        if text == 'C':
            self.expression = ""
            self.screen.text = "0"
        elif text == '=':
            try:
                self.expression = str(eval(self.expression))
                self.screen.text = self.expression
            except Exception:
                self.screen.text = "Error"
                self.expression = ""
        else:
            self.expression += text
            self.screen.text = self.expression

if __name__ == '__main__':
    CalculatorApp().run()
