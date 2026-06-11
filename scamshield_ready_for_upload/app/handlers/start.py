from aiogram import Router, types
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from app.keyboards.main_menu import get_main_menu
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database.models import User

router = Router()

@router.message(CommandStart())
async def cmd_start(message: types.Message, db: AsyncSession, state: FSMContext):
    await state.clear()
    # Userni bazaga qo'shish yoki tekshirish
    stmt = select(User).where(User.telegram_id == message.from_user.id)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()
    
    if not user:
        user = User(
            telegram_id=message.from_user.id,
            full_name=message.from_user.full_name,
            username=message.from_user.username
        )
        db.add(user)
        await db.commit()
    
    welcome_text = (
        f"Assalomu alaykum, {message.from_user.full_name}! 🛡\n\n"
        "**ScamShield AI** tizimiga xush kelibsiz. Men sizga internetdagi firibgarliklar, "
        "soxta xabarlar va shubhali havolalarni (link) aniqlashda yordam beraman.\n\n"
        "Istalgan shubhali xabar matnini menga yuboring, men uni sun'iy intellekt orqali tahlil qilib beraman.\n"
        "Quyidagi menyudan kerakli bo'limni tanlang:"
    )
    await message.answer(welcome_text, reply_markup=get_main_menu(), parse_mode="Markdown")

@router.message(lambda m: m.text == "❓ Yordam")
@router.message(Command("help"))
async def cmd_help(message: types.Message):
    help_text = (
        "🤖 **ScamShield AI imkoniyatlari:**\n\n"
        "1️⃣ **Xabarlarni tekshirish:** Sizga kelgan shubhali xabar, SMS yoki havolani yuboring. Biz uning firibgarlik ehtimolini aniqlaymiz.\n"
        "2️⃣ **Qizil bayroqlar (Red Flags):** Xabardagi shoshilinch undovlar, shaxsiy ma'lumot so'rash holatlarini topamiz.\n"
        "3️⃣ **Namuna xabarlar:** \"📚 Namuna xabarlar\" tugmasini bosish orqali haqiqiy firibgarlik skriptlari bilan tanishib chiqing.\n\n"
        "O'zingizni va yaqinlaringizni kiberjinoyatlardan asrang! 🛡"
    )
    await message.answer(help_text, parse_mode="Markdown")
