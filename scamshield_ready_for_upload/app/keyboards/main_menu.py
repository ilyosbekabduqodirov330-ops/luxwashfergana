from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

def get_main_menu():
    buttons = [
        [KeyboardButton(text="🛡 Xabarni tekshirish")],
        [KeyboardButton(text="📚 Namuna xabarlar"), KeyboardButton(text="❓ Yordam")]
    ]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)

def get_cancel_keyboard():
    buttons = [
        [KeyboardButton(text="❌ Bekor qilish")]
    ]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)

def get_examples_keyboard():
    buttons = [
        [InlineKeyboardButton(text="🎰 Soxta lotereya", callback_data="example_lottery")],
        [InlineKeyboardButton(text="🏦 Soxta bank xabari", callback_data="example_bank")],
        [InlineKeyboardButton(text="📈 Soxta investitsiya", callback_data="example_invest")],
        [InlineKeyboardButton(text="💬 Telegram akkaunt o'g'irlash", callback_data="example_tg")],
        [InlineKeyboardButton(text="✅ Haqiqiy xabar", callback_data="example_legit")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)
