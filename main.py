from kivy.app import App
from kivy.uix.widget import Widget
from kivy.clock import Clock
from kivy.graphics import Color, Rectangle, Ellipse
from kivy.core.window import Window
from kivy.uix.label import Label
import random

BOYUT = 40

class YilanOyunu(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.yilan = [list((200, 200)), list((160, 200)), list((120, 200))]
        self.yon = "Sag"
        self.yem = list((320, 320))
        self.skor = 0
        self.oyun_bitti = False
        self.dokunma_baslangic = None

        self.skor_etiketi = Label(text="Skor: 0", font_size='24sp', pos=(20, Window.height - 80))
        self.add_widget(self.skor_etiketi)
        
        self.yeni_yem()
        Clock.schedule_interval(self.guncelle, 0.15)

    def yeni_yem(self):
        max_x = int((Window.width - BOYUT) // BOYUT)
        max_y = int((Window.height - BOYUT) // BOYUT)
        self.yem = [random.randint(1, max(1, max_x - 1)) * BOYUT,
                    random.randint(1, max(1, max_y - 1)) * BOYUT]

    def on_touch_down(self, touch):
        if self.oyun_bitti:
            self.yilan = [list((200, 200)), list((160, 200)), list((120, 200))]
            self.yon = "Sag"
            self.skor = 0
            self.skor_etiketi.text = "Skor: 0"
            self.skor_etiketi.pos = (20, Window.height - 80)
            self.oyun_bitti = False
            self.yeni_yem()
            return
        self.dokunma_baslangic = (touch.x, touch.y)

    def on_touch_up(self, touch):
        if not self.dokunma_baslangic:
            return
        dx = touch.x - self.dokunma_baslangic
        dy = touch.y - self.dokunma_baslangic
        if abs(dx) > abs(dy):
            if dx > 20 and self.yon != "Sol": self.yon = "Sag"
            elif dx < -20 and self.yon != "Sag": self.yon = "Sol"
        else:
            if dy > 20 and self.yon != "Asagi": self.yon = "Yukari"
            elif dy < -20 and self.yon != "Yukari": self.yon = "Asagi"

    def guncelle(self, dt):
        if self.oyun_bitti:
            return

        bas_x, bas_y = self.yilan[0]
        if self.yon == "Sag": bas_x += BOYUT
        elif self.yon == "Sol": bas_x -= BOYUT
        elif self.yon == "Yukari": bas_y += BOYUT
        elif self.yon == "Asagi": bas_y -= BOYUT

        yeni_bas = [bas_x, bas_y]

        if (bas_x < 0 or bas_x >= Window.width or
            bas_y < 0 or bas_y >= Window.height or
            yeni_bas in self.yilan):
            self.oyun_bitti = True
            self.skor_etiketi.text = f"OYUN BITTI! Skor: {self.skor}\n(Tekrar icin dokun)"
            self.skor_etiketi.pos = (Window.width / 2 - 150, Window.height / 2)
            return

        self.yilan.insert(0, yeni_bas)

        if abs(bas_x - self.yem[0]) < BOYUT and abs(bas_y - self.yem[1]) < BOYUT:
            self.skor += 10
            self.skor_etiketi.text = f"Skor: {self.skor}"
            self.yeni_yem()
        else:
            self.yilan.pop()

        self.ciz()

    def ciz(self):
        self.canvas.before.clear()
        with self.canvas.before:
            Color(0.1, 0.1, 0.15, 1)
            Rectangle(pos=(0, 0), size=Window.size)
            Color(0.95, 0.3, 0.4, 1)
            Ellipse(pos=self.yem, size=(BOYUT, BOYUT))
            for i, parca in enumerate(self.yilan):
                if i == 0:
                    Color(0.4, 0.9, 0.5, 1)
                else:
                    Color(0.2, 0.7, 0.3, 1)
                Rectangle(pos=parca, size=(BOYUT - 2, BOYUT - 2))

class YilanApp(App):
    def build(self):
        return YilanOyunu()

if __name__ == "__main__":
    YilanApp().run()
