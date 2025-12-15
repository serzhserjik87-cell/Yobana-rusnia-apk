
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.storage.jsonstore import JsonStore
from kivy.clock import Clock
from kivy.utils import platform

from telethon.sync import TelegramClient
from telethon.errors import SessionPasswordNeededError

import threading
import queue
import os
import requests
from yt_dlp import YoutubeDL

if platform == 'android':
    from android.permissions import request_permissions, Permission
    request_permissions([Permission.READ_EXTERNAL_STORAGE, Permission.WRITE_EXTERNAL_STORAGE, Permission.INTERNET])
    from android.storage import app_storage_path
    os.chdir(app_storage_path())

class SettingsScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = 10
        self.spacing = 10

        self.add_widget(Label(text='API ID:'))
        self.api_id = TextInput(text='39152783', multiline=False)
        self.add_widget(self.api_id)

        self.add_widget(Label(text='API Hash:'))
        self.api_hash = TextInput(text='d89b354fff9886ce2ac1b7b435a3da69', multiline=False)
        self.add_widget(self.api_hash)

        self.add_widget(Label(text='Телефон:'))
        self.phone = TextInput(text='+380632927298', multiline=False)
        self.add_widget(self.phone)

        save_btn = Button(text='Сохранить')
        save_btn.bind(on_press=self.save_settings)
        self.add_widget(save_btn)

    def save_settings(self, instance):
        try:
            store = JsonStore('config.json')
            store.put('api_id', value=self.api_id.text)
            store.put('api_hash', value=self.api_hash.text)
            store.put('phone', value=self.phone.text)
            Popup(title='Успех', content=Label(text='Настройки сохранены!'), size_hint=(0.6, 0.4)).open()
        except Exception as e:
            Popup(title='Ошибка', content=Label(text=f'Ошибка: {str(e)}\nВключите права на хранилище.'), size_hint=(0.6, 0.4)).open()

class ManageScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = 10
        self.spacing = 10

        self.add_widget(Label(text='Выбрать/Добавить город:'))
        self.city_spinner = Spinner(text='Выберите город')
        self.city_spinner.bind(text=self.on_city_select)
        self.add_widget(self.city_spinner)

        add_city_btn = Button(text='Добавить город')
        add_city_btn.bind(on_press=self.add_city)
        self.add_widget(add_city_btn)

        self.add_widget(Label(text='Добавить источник (канал/чат):'))
        self.source_input = TextInput(hint_text='@username или username')
        self.add_widget(self.source_input)

        add_source_btn = Button(text='Добавить источник')
        add_source_btn.bind(on_press=self.add_source)
        self.add_widget(add_source_btn)

        self.sources_list = Label(text='Источники: Нет')
        self.add_widget(self.sources_list)

        self.add_widget(Label(text='Добавить слово (опционально):'))
        self.keyword_input = TextInput(hint_text='прилёт, дрон')
        self.add_widget(self.keyword_input)

        add_keyword_btn = Button(text='Добавить слово')
        add_keyword_btn.bind(on_press=self.add_keyword)
        self.add_widget(add_keyword_btn)

        self.keywords_list = Label(text='Слова: Нет')
        self.add_widget(self.keywords_list)

        self.load_data()

    # (остальные методы как в предыдущих, с try/except)

class SearchScreen(BoxLayout):
    # (полный код как в предыдущем сообщении, с поиском по комментариям, Rutube, YouTube, Spinner, датой)

class MainApp(App):
    # (полный код как в предыдущем)

if __name__ == '__main__':
    MainApp().run()
