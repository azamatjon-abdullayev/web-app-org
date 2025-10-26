import asyncio
import json
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

# ====== SOZLAMALAR ======
# O'Z tokeningni shu yerga kiriting:
TOKEN = "BU_YERGA_BOT_TOKENINGNI_QO'Y"
# Vercel yoki boshqa hostingga joylashtirgan index.html manzilingizni shu yerga qo'ying (HTTPS)
WEBAPP_URL = "https://buyurtma-miniapp.vercel.app"
# Guruh ID (so'rov bo'yicha): -1003143807723
GROUP_ID = -1003143807723
# =========================

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: types.Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🚖 Buyurtma berish", web_app=WebAppInfo(url=WEBAPP_URL))]
    ])
    await message.answer("👋 Salom! Buyurtma berish uchun tugmani bosing:", reply_markup=kb)

# WebApp orqali yuborilgan ma'lumotni qabul qilamiz
@dp.message(lambda message: bool(message.web_app_data))
async def webapp_handler(message: types.Message):
    try:
        data_str = message.web_app_data.data  # JSON string
        data = json.loads(data_str)
    except Exception as e:
        await message.answer("❌ Ma'lumotni qabul qilishda xato. Iltimos, qayta urinib ko'ring.")
        return

    # Formatlangan xabar tayyorlaymiz
    text = (
        f"📥 *Yangi buyurtma*\n"
        f"👤 Foydalanuvchi: {message.from_user.full_name} (id: {message.from_user.id})\n\n"
        f"📍 *Qayerdan:* {data.get('from', '—')}\n"
        f"📍 *Qayerga:* {data.get('to', '—')}\n"
        f"🚗 *Mashina:* {data.get('car', '—')}\n"
        f"👥 *Yo‘lovchilar:* {data.get('people', '—')}\n"
    )

    # Guruhga yuboramiz
    try:
        await bot.send_message(GROUP_ID, text, parse_mode='Markdown')
    except Exception as e:
        # Agar guruhga yuborishda xato bo'lsa, adminga info qaytaramiz
        await message.answer("❗ Guruhga yuborishda xato bo'ldi. Iltimos token va guruh ID to'g'riligini tekshiring.")
        print("Send to group error:", e)
        return

    # Foydalanuvchiga tasdiq
    await message.answer("✅ Buyurtmangiz qabul qilindi! Tez orada operator bog'lanadi.")

async def main():
    print("🤖 Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
