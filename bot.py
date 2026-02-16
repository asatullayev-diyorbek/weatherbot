import pprint

from aiogram import Bot, Dispatcher, types
import asyncio
import requests
from aiogram.types import Update, KeyboardButton, ReplyKeyboardMarkup

BOT_TOKEN = "YOUR_TOKEN"
OPEN_WEATHER_API_KEY = "YOUR_TOKEN"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

tugmalar = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Fergana"),
            KeyboardButton(text="Tashkent"),
        ],
        [
            KeyboardButton(text="Andijan"),
            KeyboardButton(text="Bukhara"),
        ]
    ],
resize_keyboard=True
)

weather_icons = {
    "01d": "☀️",  # Clear sky
    "01n": "🌙",  # Clear sky night
    "02d": "⛅️",  # Few clouds
    "02n": "🌥",  # Few clouds night
    "03d": "☁️",  # Scattered clouds
    "03n": "☁️",  # Scattered clouds night
    "04d": "☁️",  # Broken clouds
    "04n": "☁️",  # Broken clouds night
    "09d": "🌧",  # Shower rain
    "09n": "🌧",  # Shower rain night
    "10d": "🌦",  # Rain
    "10n": "🌦",  # Rain night
    "11d": "⛈",  # Thunderstorm
    "11n": "⛈",  # Thunderstorm night
    "13d": "❄️",  # Snow
    "13n": "❄️",  # Snow night
    "50d": "🌫",  # Mist
    "50n": "🌫"  # Mist night
}


async def weather(shahar) -> None:
    url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={shahar}&"
            f"appid={OPEN_WEATHER_API_KEY}&"
            f"units=metric&lang=uz"
        )

    response = requests.get(url)
    data = response.json()
    return data


@dp.message()
async def messages(message: types.Message):
    ism = message.from_user.first_name
    familiya = message.from_user.last_name

    if message.text == "/start":
        await message.answer(
            f"Salom, {ism} {familiya} \n\n"
            "Bu bot sizga ob-havo ma'lumotlarini olishda yordam beradi!",
            reply_markup=tugmalar,
        )
        return


    if message.text == "/info":
        await message.answer(
            "Botni ishlab chiqishda qatnashganlar ro'yxati!\n\n"
            "1. Makhsudov Temur\n"
            "2. Qobilov Alisher\n"
            "3. Sultonov Behruzbek\n"
            "4. Narimonov Mumtozbek\n"
            "5. Soliyev Mustafo\n"
            "6. Mirahmadjonov Mironshoh\n"
            "7. Noraliyev Hojiakbar\n"
            "8. Hasanjonov Jahondor\n"
            "9. Muhammadusmonov Shoxdiyor\n"
            "10. Nematov Muhammadrizo\n"
            "11. Hamidullayev Fayzullo\n"
            "12. Abdurahmonova Mushtariy\n"
            "13. Asatullayev Diyorbek",
            reply_markup=tugmalar
        )
        return

    if message.text == "/help":
        await message.answer(
            "Ob-havo ma'lumotini olish uchun shahar nomini ingliz tilida yuboring!\n\n"
            "/start - Boshlash\n"
            "/info - Jamoa haqida\n"
            "/help - Yordam",
            reply_markup = tugmalar,
        )
        return

    data = await weather(shahar=message.text)

    if data['cod'] == 200:
        await message.answer(
            f"Shahar: {message.text.capitalize()}\n\n"
            f"Harorat: {data['main']['temp']} ℃\n"
            f"Holat: {weather_icons[data['weather'][0]['icon']]} {data['weather'][0]['main']}"
        )
    else:
        await message.answer(
            "Shahar ma'lumotlari topilmadi",
            reply_markup=tugmalar,
        )


async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

asyncio.run(main())

