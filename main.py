from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

class VoiceModApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        self.title_label = Label(text='[b]Modificador de Voz Anti-Eco[/b]', markup=True, font_size=22, size_hint_y=None, height=50)
        layout.add_widget(self.title_label)
        
        self.status_label = Label(text='Status: Desativado', font_size=18, size_hint_y=None, height=40)
        layout.add_widget(self.status_label)
        
        self.btn_start = Button(text='Ligar Modificador', background_color=(0.1, 0.7, 0.3, 1), font_size=18)
        self.btn_start.bind(on_press=self.start_mod)
        layout.add_widget(self.btn_start)
        
        self.btn_stop = Button(text='Desligar', background_color=(0.8, 0.2, 0.2, 1), font_size=18)
        self.btn_stop.bind(on_press=self.stop_mod)
        layout.add_widget(self.btn_stop)
        
        return layout

    def start_mod(self, instance):
        self.status_label.text = 'Status: Ativo (Anti-Eco Ligado)'

    def stop_mod(self, instance):
        self.status_label.text = 'Status: Desativado'

if __name__ == '__main__':
    VoiceModApp().run()
