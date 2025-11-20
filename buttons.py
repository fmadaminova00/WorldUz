from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

btn=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="IT Live oquv markazi haqida.")],
    [KeyboardButton(text="📚Kurslar"),KeyboardButton(text="🧑‍🏫Mentorlar")],
    [KeyboardButton(text="📞Biz bilan bog'lanish",request_contact=True),KeyboardButton(text="📍Lokatsiyamiz")]
],resize_keyboard=True)

kurslar=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Foundation"),KeyboardButton(text="Fronted")],
    [KeyboardButton(text="Orqaga🔙")],

])



