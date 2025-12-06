from aiogram.enums import PollType
from aiogram.types import (
    KeyboardButton,
    ReplyKeyboardMarkup,
    KeyboardButtonPollType,
    #ReplyKeyboardRemove
)
from aiogram.types import (
    KeyboardButtonRequestChat,
    KeyboardButtonRequestUser,
    KeyboardButtonRequestUsers,
    #ReplyKeyboardRemove
)
from aiogram.types.web_app_info import WebAppInfo
from aiogram.utils.keyboard import ReplyKeyboardBuilder

keybutton_1 = KeyboardButton(text='да')
keybutton_2 = KeyboardButton(text='нет')
buttons = [KeyboardButton(text=f'кнопка {i}') for i in range(0,5)]

contact_button = KeyboardButton(
    text='Отправить телефон',
    request_contact=True
)
geo_btn = KeyboardButton(
    text='Отправить геолокацию',
    request_location=True
)
poll_btn = KeyboardButton(
    text='Создать опрос',
    request_poll= KeyboardButtonPollType(type=PollType.REGULAR)
)
quiz_btn = KeyboardButton(
    text='Создать квиз',
    request_poll= KeyboardButtonPollType(type=PollType.QUIZ)
)
user_btn = KeyboardButton(
    text='Выберете пользователя',
    request_user= KeyboardButtonRequestUser(
        request_id=42,
        user_is_premium=False
    )
)
users_btn = KeyboardButton(
    text='Выберете пользователей',
    request_users= KeyboardButtonRequestUsers(
        request_id=77,
        user_is_premium=False,
        max_quantity= 3
    )
)
chat_btn = KeyboardButton(
    text='Выберете пользователей',
    request_chat= KeyboardButtonRequestChat(
        request_id=1408,
        chat_is_channel=False,
        chat_is_forum=False
    )
)
web_app_btn = KeyboardButton(
    text='Start app',
    web_app=WebAppInfo(url='https://www.youtube.com/')
)

kb_builder = ReplyKeyboardBuilder()
kb_builder_1 = ReplyKeyboardBuilder()
kb_builder_2 = ReplyKeyboardBuilder()

keyboard_1 : list[list[KeyboardButton]] = [
    buttons[0:2],
    buttons[2:4],
    [buttons[4]]
]

keyboard = ReplyKeyboardMarkup(
    keyboard=[[keybutton_1, keybutton_2]],
    resize_keyboard=True,
    one_time_keyboard=True
)
my_keyboard = ReplyKeyboardMarkup(
    keyboard=keyboard_1,
    resize_keyboard=True,
    one_time_keyboard=True
)

web_keyboard = ReplyKeyboardMarkup(
    keyboard=[[web_app_btn]],
    resize_keyboard=True,
    one_time_keyboard=True
)

kb_builder.row(poll_btn, quiz_btn, width=1)
kb_builder.adjust(2,1, repeat= True)

kb_builder_1.row(contact_button, geo_btn, width=1)
kb_builder_2.row(user_btn, users_btn, chat_btn, width=1)