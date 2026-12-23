import os

# Включаем поддержку MP3 на Windows (на Android Kivy сам использует системный плеер)
if os.name == "nt":
  os.environ["KIVY_AUDIO"] = "ffpyplayer"

import json
import math
import random
from kivy.app import App
from kivy.clock import Clock
from kivy.core.audio import SoundLoader
from kivy.core.window import Window
from kivy.graphics import Color, Ellipse, Line, Rectangle, Triangle
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.slider import Slider
from kivy.uix.textinput import TextInput
from kivy.uix.widget import Widget
from kivy.utils import escape_markup, platform
from plyer import filechooser

# На компьютере задаем размер окна как у смартфона для удобного теста
if platform in ("win", "linux", "macosx"):
  Window.size = (420, 780)


def get_config_path():
  """Хранит настройки в папке данных приложения (работает и на ПК, и на Android)"""
  app = App.get_running_app()
  if app and platform == "android":
    return os.path.join(app.user_data_dir, "soundboard_config.json")
  return "soundboard_config.json"


def get_downloads_folder():
  """Автоматически находит папку Загрузки на Windows и Android"""
  if platform == "android":
    android_downloads = "/storage/emulated/0/Download"
    if os.path.exists(android_downloads):
      return android_downloads
  home = os.path.expanduser("~")
  downloads = os.path.join(home, "Downloads")
  if os.path.exists(downloads):
    return downloads
  return home


class NewYearDecor(Widget):
  """Новогодний фон со снегом, ёлками, подарками и летающим Дедом Морозом"""

  def __init__(self, **kwargs):
    super().__init__(**kwargs)
    self.snowflakes = []
    for _ in range(45):
      self.snowflakes.append([
          random.uniform(0, Window.width),
          random.uniform(0, Window.height),
          random.uniform(dp(2), dp(5)),
          random.uniform(dp(0.8), dp(2.0)),
      ])

    self.santa_x = -dp(220)
    self.santa_phase = 0.0

    Clock.schedule_interval(self.update_scene, 1 / 30.0)

  def on_touch_down(self, touch):
    return False

  def update_scene(self, dt):
    w, h = self.size
    if w <= 0 or h <= 0:
      return

    for flake in self.snowflakes:
      flake[1] -= flake[3]
      flake[0] += random.uniform(-0.4, 0.4)
      if flake[1] < 0:
        flake[1] = h
        flake[0] = random.uniform(0, w)

    self.santa_x += dp(1.1)
    self.santa_phase += 0.05
    if self.santa_x > w + dp(50):
      self.santa_x = -dp(230)

    self.draw_scene()

  def draw_reindeer(self, x, y, is_leader=False):
    Color(0.55, 0.33, 0.16, 1)
    Ellipse(pos=(x, y), size=(dp(26), dp(13)))
    Ellipse(pos=(x + dp(20), y + dp(8)), size=(dp(9), dp(12)))
    Ellipse(pos=(x + dp(22), y + dp(14)), size=(dp(12), dp(8)))

    Line(
        points=[x + dp(5), y + dp(3), x - dp(2), y - dp(6)],
        width=dp(1.5),
    )
    Line(
        points=[x + dp(20), y + dp(3), x + dp(27), y - dp(5)],
        width=dp(1.5),
    )

    Color(0.85, 0.75, 0.55, 1)
    Line(
        points=[
            x + dp(25),
            y + dp(21),
            x + dp(22),
            y + dp(30),
            x + dp(18),
            y + dp(27),
        ],
        width=dp(1.2),
    )
    Line(
        points=[x + dp(22), y + dp(30), x + dp(26), y + dp(32)],
        width=dp(1.2),
    )

    if is_leader:
      Color(1, 0.1, 0.1, 1)
      Ellipse(pos=(x + dp(32), y + dp(16)), size=(dp(4.5), dp(4.5)))
    else:
      Color(0.2, 0.1, 0.05, 1)
      Ellipse(pos=(x + dp(32), y + dp(16)), size=(dp(3.5), dp(3.5)))

  def draw_santa_sleigh(self, base_x, base_y):
    Color(1, 0.82, 0.15, 1)
    Line(
        points=[
            base_x - dp(5),
            base_y + dp(4),
            base_x,
            base_y,
            base_x + dp(58),
            base_y,
            base_x + dp(66),
            base_y + dp(7),
        ],
        width=dp(2),
    )
    Line(
        points=[base_x + dp(12), base_y, base_x + dp(12), base_y + dp(6)],
        width=dp(1.5),
    )
    Line(
        points=[base_x + dp(44), base_y, base_x + dp(44), base_y + dp(6)],
        width=dp(1.5),
    )

    Color(0.15, 0.55, 0.25, 1)
    Ellipse(pos=(base_x + dp(4), base_y + dp(10)), size=(dp(20), dp(22)))

    Color(0.9, 0.1, 0.15, 1)
    Ellipse(pos=(base_x + dp(24), base_y + dp(10)), size=(dp(20), dp(22)))
    Color(1, 0.82, 0.72, 1)
    Ellipse(pos=(base_x + dp(28), base_y + dp(28)), size=(dp(12), dp(12)))
    Color(1, 1, 1, 1)
    Triangle(
        points=[
            base_x + dp(30),
            base_y + dp(31),
            base_x + dp(42),
            base_y + dp(31),
            base_x + dp(37),
            base_y + dp(20),
        ]
    )
    Color(0.9, 0.1, 0.15, 1)
    Triangle(
        points=[
            base_x + dp(27),
            base_y + dp(37),
            base_x + dp(40),
            base_y + dp(37),
            base_x + dp(25),
            base_y + dp(46),
        ]
    )
    Color(1, 1, 1, 1)
    Ellipse(pos=(base_x + dp(22), base_y + dp(44)), size=(dp(5), dp(5)))

    Color(0.8, 0.08, 0.12, 1)
    Rectangle(pos=(base_x + dp(4), base_y + dp(5)), size=(dp(48), dp(14)))
    Ellipse(pos=(base_x + dp(42), base_y + dp(5)), size=(dp(18), dp(16)))

    r1_x = base_x + dp(85)
    r1_y = base_y + dp(8) + math.sin(self.santa_phase + 0.6) * dp(3)
    r2_x = base_x + dp(135)
    r2_y = base_y + dp(10) + math.sin(self.santa_phase + 1.2) * dp(3)

    Color(1, 0.85, 0.3, 0.8)
    Line(
        points=[
            base_x + dp(55),
            base_y + dp(14),
            r1_x + dp(15),
            r1_y + dp(8),
            r2_x + dp(15),
            r2_y + dp(8),
        ],
        width=dp(1.2),
    )

    self.draw_reindeer(r1_x, r1_y, is_leader=False)
    self.draw_reindeer(r2_x, r2_y, is_leader=True)

  def draw_tree(self, cx, base_y, scale=1.0):
    s = dp(1) * scale
    Color(0.45, 0.25, 0.1, 1)
    Rectangle(pos=(cx - 6 * s, base_y), size=(12 * s, 16 * s))

    Color(0.08, 0.55, 0.18, 1)
    Triangle(
        points=[
            cx - 35 * s,
            base_y + 15 * s,
            cx + 35 * s,
            base_y + 15 * s,
            cx,
            base_y + 55 * s,
        ]
    )
    Color(0.1, 0.65, 0.22, 1)
    Triangle(
        points=[
            cx - 28 * s,
            base_y + 40 * s,
            cx + 28 * s,
            base_y + 40 * s,
            cx,
            base_y + 78 * s,
        ]
    )
    Color(0.12, 0.75, 0.28, 1)
    Triangle(
        points=[
            cx - 20 * s,
            base_y + 65 * s,
            cx + 20 * s,
            base_y + 65 * s,
            cx,
            base_y + 100 * s,
        ]
    )

    Color(1, 0.85, 0.1, 1)
    Ellipse(pos=(cx - 6 * s, base_y + 96 * s), size=(12 * s, 12 * s))

    Color(0.95, 0.15, 0.15, 1)
    Ellipse(pos=(cx - 14 * s, base_y + 24 * s), size=(7 * s, 7 * s))
    Ellipse(pos=(cx + 8 * s, base_y + 48 * s), size=(7 * s, 7 * s))
    Color(0.2, 0.7, 1, 1)
    Ellipse(pos=(cx + 10 * s, base_y + 22 * s), size=(7 * s, 7 * s))
    Ellipse(pos=(cx - 10 * s, base_y + 52 * s), size=(7 * s, 7 * s))

  def draw_gift(self, x, y, w, h, box_color, ribbon_color):
    Color(*box_color)
    Rectangle(pos=(x, y), size=(w, h))
    Color(*ribbon_color)
    Rectangle(pos=(x + w * 0.42, y), size=(w * 0.16, h))
    Rectangle(pos=(x, y + h * 0.42), size=(w, h * 0.16))

  def draw_scene(self):
    self.canvas.clear()
    w, h = self.size
    with self.canvas:
      Color(0.05, 0.09, 0.18, 1)
      Rectangle(pos=self.pos, size=self.size)

      santa_y = h * 0.76 + math.sin(self.santa_phase) * dp(12)
      self.draw_santa_sleigh(self.santa_x, santa_y)

      self.draw_tree(dp(42), dp(8), scale=0.85)
      self.draw_gift(
          dp(72), dp(8), dp(24), dp(20), (0.85, 0.15, 0.2, 1), (1, 0.85, 0.1, 1)
      )
      self.draw_gift(
          dp(100), dp(8), dp(18), dp(16), (0.15, 0.5, 0.9, 1), (1, 1, 1, 1)
      )

      self.draw_tree(w - dp(42), dp(8), scale=0.85)
      self.draw_gift(
          w - dp(98),
          dp(8),
          dp(26),
          dp(22),
          (0.6, 0.2, 0.85, 1),
          (1, 0.85, 0.1, 1),
      )

      Color(1, 1, 1, 0.75)
      for flake in self.snowflakes:
        Ellipse(pos=(flake[0], flake[1]), size=(flake[2], flake[2]))


class SoundButton(Button):

  def __init__(self, btn_id, app_ref, **kwargs):
    super().__init__(**kwargs)
    self.btn_id = str(btn_id)
    self.app_ref = app_ref
    self.sound_path = ""
    self.sound_obj = None
    self.artist_text = f"Звук {int(btn_id)+1}"
    self.song_text = "(нажми)"
    self._long_press_event = None
    self._is_long_press = False

    self.markup = True
    self.halign = "center"
    self.valign = "middle"
    self.padding = (dp(6), dp(6))
    self.line_height = 1.15
    self.bind(size=self.setter("text_size"))

    if int(btn_id) % 2 == 0:
      self.background_color = (0.85, 0.18, 0.22, 0.88)
    else:
      self.background_color = (0.12, 0.58, 0.28, 0.88)

    self.update_display_text()

  def update_display_text(self):
    """Форматирует текст на кнопке: сверху крупно исполнитель, снизу мельче название"""
    top = escape_markup(self.artist_text.strip())
    bottom_raw = self.song_text.strip()

    # Если файл не выбран и нижняя строчка пустая — всегда показываем подсказку (нажми)
    if not bottom_raw and not self.sound_path:
      bottom_raw = "(нажми)"

    bottom = escape_markup(bottom_raw)

    top_size = int(sp(15))
    bottom_size = int(sp(12))

    if top and bottom:
      self.text = (
          f"[b][size={top_size}][color=#FFFFFF]{top}[/color][/size][/b]\n"
          f"[size={bottom_size}][color=#FFE066]{bottom}[/color][/size]"
      )
    elif top:
      self.text = f"[b][size={top_size}][color=#FFFFFF]{top}[/color][/size][/b]"
    elif bottom:
      self.text = (
          f"[size={bottom_size}][color=#FFE066]{bottom}[/color][/size]"
      )
    else:
      self.text = f"[size={bottom_size}][color=#CCCCCC](нажми)[/color][/size]"

  def preload_sound(self):
    if self.sound_obj:
      try:
        self.sound_obj.stop()
        self.sound_obj.unload()
      except Exception:
        pass
      self.sound_obj = None

    if self.sound_path and os.path.exists(self.sound_path):
      self.sound_obj = SoundLoader.load(self.sound_path)
      if self.sound_obj:
        self.sound_obj.volume = self.app_ref.current_volume

  def on_touch_down(self, touch):
    if self.collide_point(*touch.pos):
      self._is_long_press = False
      self._long_press_event = Clock.schedule_once(self.trigger_settings, 0.5)

      if self.sound_obj:
        self.app_ref.stop_all_sounds(None)
        self.sound_obj.volume = self.app_ref.current_volume
        self.sound_obj.play()
      else:
        self.app_ref.open_settings_popup(self)

    return super().on_touch_down(touch)

  def on_touch_up(self, touch):
    if self._long_press_event:
      self._long_press_event.cancel()
      self._long_press_event = None
    return super().on_touch_up(touch)

  def trigger_settings(self, dt):
    self._is_long_press = True
    self.app_ref.stop_all_sounds(None)
    self.app_ref.open_settings_popup(self)


class SoundboardApp(App):

  def build(self):
    self.title = "New Year Game Soundboard"
    self.config_data = self.load_config()
    self.current_volume = min(1.0, float(self.config_data.get("volume", 1.0)))
    self.buttons = {}

    Window.bind(on_request_close=self.on_window_close)

    if platform == "android":
      self.request_android_permissions()

    root = FloatLayout()
    self.decor = NewYearDecor()
    root.add_widget(self.decor)

    main_box = BoxLayout(orientation="vertical", spacing=dp(8), padding=dp(12))

    # Верхняя панель меню
    top_menu = BoxLayout(size_hint_y=None, height=dp(44), spacing=dp(8))

    title_lbl = Label(
        text="НОВОГОДНИЙ ПУЛЬТ",
        font_size=sp(15),
        bold=True,
        color=(1, 0.88, 0.25, 1),
        halign="left",
        valign="middle",
    )
    title_lbl.bind(size=title_lbl.setter("text_size"))

    btn_stop_all = Button(
        text="Стоп",
        size_hint_x=None,
        width=dp(85),
        background_color=(0.95, 0.65, 0.1, 1),
        font_size=sp(15),
        bold=True,
    )
    btn_stop_all.bind(on_release=self.stop_all_sounds)

    btn_exit = Button(
        text="X",
        size_hint_x=None,
        width=dp(44),
        background_color=(0.9, 0.15, 0.15, 1),
        font_size=sp(17),
        bold=True,
    )
    btn_exit.bind(on_release=self.safe_exit)

    top_menu.add_widget(title_lbl)
    top_menu.add_widget(btn_stop_all)
    top_menu.add_widget(btn_exit)
    main_box.add_widget(top_menu)

    # Панель регулировки громкости (0–100%)
    vol_box = BoxLayout(size_hint_y=None, height=dp(36), spacing=dp(8))

    self.vol_label = Label(
        text=f"Громкость: {int(self.current_volume * 100)}%",
        size_hint_x=None,
        width=dp(125),
        font_size=sp(14),
        bold=True,
        color=(1, 1, 1, 1),
        halign="left",
        valign="middle",
    )
    self.vol_label.bind(size=self.vol_label.setter("text_size"))

    vol_slider = Slider(
        min=0.0,
        max=1.0,
        value=self.current_volume,
        step=0.01,
    )
    vol_slider.bind(value=self.on_volume_change)
    vol_slider.bind(on_touch_up=self.on_volume_touch_up)

    vol_box.add_widget(self.vol_label)
    vol_box.add_widget(vol_slider)
    main_box.add_widget(vol_box)

    # Сетка 3x3 (9 кнопок)
    grid = GridLayout(cols=3, spacing=dp(10))

    for i in range(9):
      btn_id = str(i)
      saved_info = self.config_data.get(btn_id, {})

      btn = SoundButton(btn_id=btn_id, app_ref=self)
      if "artist" in saved_info or "song" in saved_info:
        btn.artist_text = saved_info.get("artist", "")
        btn.song_text = saved_info.get("song", "")
      elif "text" in saved_info:
        parts = saved_info["text"].split("\n", 1)
        btn.artist_text = parts[0]
        btn.song_text = parts[1] if len(parts) > 1 else ""

      btn.sound_path = saved_info.get("path", "")
      btn.update_display_text()
      btn.preload_sound()

      self.buttons[btn_id] = btn
      grid.add_widget(btn)

    main_box.add_widget(grid)
    root.add_widget(main_box)
    return root

  def on_volume_change(self, instance, value):
    """Меняет громкость в реальном времени для всех звуков"""
    self.current_volume = round(value, 2)
    self.vol_label.text = f"Громкость: {int(self.current_volume * 100)}%"
    for btn in self.buttons.values():
      if btn.sound_obj:
        try:
          btn.sound_obj.volume = self.current_volume
        except Exception:
          pass

  def on_volume_touch_up(self, instance, touch):
    """Сохраняет выбранную громкость после отпускания ползунка"""
    if instance.collide_point(*touch.pos):
      self.config_data["volume"] = self.current_volume
      self.save_config()

  def request_android_permissions(self):
    try:
      from android.permissions import Permission, request_permissions

      request_permissions([
          Permission.READ_EXTERNAL_STORAGE,
          Permission.READ_MEDIA_AUDIO,
      ])
    except Exception:
      pass

  def stop_all_sounds(self, instance):
    for btn in self.buttons.values():
      if btn.sound_obj:
        try:
          btn.sound_obj.stop()
        except Exception:
          pass

  def cleanup_audio(self):
    for btn in self.buttons.values():
      if btn.sound_obj:
        try:
          btn.sound_obj.stop()
          btn.sound_obj.unload()
        except Exception:
          pass
        btn.sound_obj = None

  def on_window_close(self, *args):
    self.cleanup_audio()
    self.stop()
    os._exit(0)

  def safe_exit(self, instance):
    self.cleanup_audio()
    self.stop()
    os._exit(0)

  def open_settings_popup(self, button):
    content = BoxLayout(orientation="vertical", spacing=dp(8), padding=dp(10))

    # Поле 1: Исполнитель / Заголовок (сверху)
    lbl_artist = Label(
        text="Исполнитель (или заголовок):",
        size_hint_y=None,
        height=dp(22),
        font_size=sp(14),
        halign="left",
        valign="middle",
    )
    lbl_artist.bind(size=lbl_artist.setter("text_size"))
    content.add_widget(lbl_artist)

    artist_input = TextInput(
        text=button.artist_text,
        multiline=False,
        size_hint_y=None,
        height=dp(40),
        font_size=sp(15),
    )
    content.add_widget(artist_input)

    # Поле 2: Название песни (снизу)
    lbl_song = Label(
        text="Название песни (снизу):",
        size_hint_y=None,
        height=dp(22),
        font_size=sp(14),
        halign="left",
        valign="middle",
    )
    lbl_song.bind(size=lbl_song.setter("text_size"))
    content.add_widget(lbl_song)

    initial_song = (
        "" if button.song_text == "(нажми)" else button.song_text
    )
    song_input = TextInput(
        text=initial_song,
        multiline=False,
        size_hint_y=None,
        height=dp(40),
        font_size=sp(15),
    )
    content.add_widget(song_input)

    file_label = Label(
        text=f"Файл: {os.path.basename(button.sound_path) if button.sound_path else 'не выбран'}",
        size_hint_y=None,
        height=dp(24),
        font_size=sp(13),
    )
    content.add_widget(file_label)

    selected_file = [button.sound_path]

    def on_file_chosen(selection):
      if selection:
        selected_file[0] = selection[0]
        filename = os.path.basename(selection[0])
        file_label.text = f"Файл: {filename}"

        base_name = os.path.splitext(filename)[0]
        if (
            not artist_input.text.strip()
            or artist_input.text.startswith("Звук ")
        ) and not song_input.text.strip():
          if " - " in base_name:
            parts = base_name.split(" - ", 1)
            artist_input.text = parts[0].strip()
            song_input.text = parts[1].strip()
          else:
            artist_input.text = base_name.strip()

    def choose_mp3(instance):
      downloads_dir = get_downloads_folder()
      filechooser.open_file(
          path=downloads_dir,
          on_selection=on_file_chosen,
          filters=[
              ("Audio files", "*.mp3", "*.wav", "*.ogg", "*.m4a"),
              ("All files", "*.*"),
          ],
      )

    btn_choose = Button(
        text="Выбрать музыку (Загрузки)",
        size_hint_y=None,
        height=dp(46),
        font_size=sp(15),
    )
    btn_choose.bind(on_release=choose_mp3)
    content.add_widget(btn_choose)

    action_box = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(46))
    btn_save = Button(
        text="Сохранить",
        background_color=(0.2, 0.8, 0.2, 1),
        font_size=sp(15),
        bold=True,
    )
    btn_cancel = Button(
        text="Отмена",
        background_color=(0.8, 0.2, 0.2, 1),
        font_size=sp(15),
        bold=True,
    )
    action_box.add_widget(btn_save)
    action_box.add_widget(btn_cancel)
    content.add_widget(action_box)

    popup = Popup(
        title=f"Настройка кнопки #{int(button.btn_id)+1}",
        content=content,
        size_hint=(0.92, None),
        height=dp(375),
    )

    def save_changes(instance):
      button.artist_text = artist_input.text
      button.song_text = song_input.text
      button.sound_path = selected_file[0]
      button.update_display_text()
      button.preload_sound()

      self.config_data[button.btn_id] = {
          "artist": button.artist_text,
          "song": button.song_text,
          "path": button.sound_path,
      }
      self.save_config()
      popup.dismiss()

    btn_save.bind(on_release=save_changes)
    btn_cancel.bind(on_release=popup.dismiss)

    popup.open()

  def load_config(self):
    cfg_path = get_config_path()
    if os.path.exists(cfg_path):
      try:
        with open(cfg_path, "r", encoding="utf-8") as f:
          return json.load(f)
      except Exception:
        return {}
    return {}

  def save_config(self):
    cfg_path = get_config_path()
    with open(cfg_path, "w", encoding="utf-8") as f:
      json.dump(self.config_data, f, ensure_ascii=False, indent=4)


if __name__ == "__main__":
  SoundboardApp().run()
