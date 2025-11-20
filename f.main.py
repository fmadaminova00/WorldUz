import asyncio


from aiogram import Bot, Dispatcher,F
from aiogram.filters import Command
from aiogram.types import Message
from buttons import btn,kurslar


TOKEN = "8492426081:AAFfy0NBZw7oSmz25gCfqUwuy_IhM-0TqvM"


dp = Dispatcher()



# Command handler
@dp.message(Command("start"))
async def command_start_handler(msg: Message) -> None:
    await msg.answer(f"Assalomu aleykum {msg.from_user.full_name}.",reply_markup=btn)


@dp.message(F.text=="IT Live oquv markazi haqida.")
async def command_back_handler(msg: Message) -> None:
    await msg.answer("""Biz haqimizda
IT LIVE ACADEMY - 08.09.2022 yil tashkil etilgan va hozirgacha faoliyat olib kelmoqda. 
IT LIVE ACADEMY kompaniyasining asosiy faoliyat turi ikkiga bo'linadi, -Kelajak kasblariga o'qitish -IT sohasida xizmatlarini yetkazib berish dan iborat. 
Bizning akademiyamiz axborot texnologiyalarining barcha tendensiyalari bilan yaqindan tanishtiradi. 
Shinam o‘quv binosi va zamonaviy texnologiyalarga asoslangan kurslar dasturi bilan yurtimizning eng yirik, xalqaro kompaniyalarida IT karyerangizni boshlaysiz.""")


@dp.message(F.text=="📚Kurslar")
async def courses_reply(msg: Message) -> None:
    await msg.answer("Bizning kurslar.",reply_markup=kurslar)






# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
