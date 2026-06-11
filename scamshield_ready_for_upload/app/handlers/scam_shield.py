from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from app.states.scam_states import ScamCheckState
from app.services.scam_analyzer import analyze_message, get_gauge
from app.keyboards.main_menu import get_cancel_keyboard, get_main_menu, get_examples_keyboard
import asyncio

router = Router()

@router.message(F.text == "🛡 Xabarni tekshirish")
async def process_check_start(message: types.Message, state: FSMContext):
    await state.set_state(ScamCheckState.waiting_for_message)
    await message.answer(
        "📝 Iltimos, tekshirmoqchi bo'lgan matnni, SMSni yoki xabarni shu yerga yuboring (yoki pastga qistiring):",
        reply_markup=get_cancel_keyboard()
    )

@router.message(F.text == "❌ Bekor qilish")
async def process_cancel(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer("Amal bekor qilindi.", reply_markup=get_main_menu())

@router.message(ScamCheckState.waiting_for_message)
async def process_scam_message(message: types.Message, state: FSMContext):
    text = message.text
    if not text:
        await message.answer("Iltimos, matnli xabar yuboring.")
        return

    # Simulate AI thinking
    wait_msg = await message.answer("⏳ *Sun'iy intellekt xabarni tahlil qilmoqda...*", parse_mode="Markdown")
    await asyncio.sleep(1.5)
    
    result = analyze_message(text)
    
    # Format the response
    flags_text = "\n".join([f"  {flag}" for flag in result["flags"]]) if result["flags"] else "  🟢 Topilmadi"
    
    response = (
        f"🛡 **ScamShield Tahlil Natijasi**\n"
        f"━━━━━━━━━━━━━━━━━━\n"
        f"📊 **Xavf darajasi:** {get_gauge(result['score'])}\n"
        f"🚨 **Holati:** {result['level']}\n\n"
        f"🚩 **Qizil bayroqlar (Red Flags):**\n{flags_text}\n\n"
        f"💡 **Tushuntirish:** {result['explanation']}\n\n"
        f"🛡 **Maslahat:** {result['tips']}"
    )
    
    await wait_msg.delete()
    await message.answer(response, parse_mode="Markdown", reply_markup=get_main_menu())
    await state.clear()


@router.message(F.text == "📚 Namuna xabarlar")
async def process_examples(message: types.Message):
    await message.answer(
        "Quyidagi namunalardan birini tanlab, ScamShield qanday ishlashini sinab ko'ring:",
        reply_markup=get_examples_keyboard()
    )

@router.callback_query(F.data.startswith("example_"))
async def process_example_callback(callback: types.CallbackQuery):
    example_type = callback.data.split("_")[1]
    
    examples = {
        "lottery": "TABRIKLAYMIZ!!! Siz iPhone 15 Pro Max yutib oldingiz! Sovg'ani olish uchun darhol quyidagi ssilkaga kiring va pochta xarajatlari uchun karta raqamingiz va SMS kodni kiriting: http://bepul-iphone-yutuq.ru/olish shoshilinch!!!",
        "bank": "HURMATLI MIJOZ! Sizning bank kartangiz bloklandi. Qayta tiklash uchun zudlik bilan ushbu ssilkaga o'tib, parolingizni tasdiqlash kodi bilan kiriting: http://uzcard-security.top/login",
        "invest": "Assalomu alaykum! Bizning yangi investitsiya loyihamizga qo'shiling va kuniga 50% foyda oling! Dastlabki to'lov atigi 100 ming so'm. Click yoki Payme orqali pul o'tkazishingiz mumkin. Kafolat 100%!",
        "tg": "Sizning Telegram akkauntingizga boshqa qurilmadan kirishga urinish bo'ldi. Agar bu siz bo'lmasangiz, tasdiqlash uchun sms kodni ushbu botga yuboring, aks holda akkauntingiz o'chiriladi!",
        "legit": "Assalomu alaykum. Bugun soat 15:00 da majlis bo'ladi. Barchani kutamiz. Savollar bo'lsa telefon orqali bog'lanishingiz mumkin."
    }
    
    text = examples.get(example_type, "")
    
    # Send the fake message
    await callback.message.answer(f"📥 **Namuna xabar:**\n\n_{text}_", parse_mode="Markdown")
    
    # Simulate AI thinking
    wait_msg = await callback.message.answer("⏳ *Sun'iy intellekt xabarni tahlil qilmoqda...*", parse_mode="Markdown")
    await asyncio.sleep(1.5)
    
    result = analyze_message(text)
    
    flags_text = "\n".join([f"  {flag}" for flag in result["flags"]]) if result["flags"] else "  🟢 Topilmadi"
    
    response = (
        f"🛡 **ScamShield Tahlil Natijasi**\n"
        f"━━━━━━━━━━━━━━━━━━\n"
        f"📊 **Xavf darajasi:** {get_gauge(result['score'])}\n"
        f"🚨 **Holati:** {result['level']}\n\n"
        f"🚩 **Qizil bayroqlar (Red Flags):**\n{flags_text}\n\n"
        f"💡 **Tushuntirish:** {result['explanation']}\n\n"
        f"🛡 **Maslahat:** {result['tips']}"
    )
    
    await wait_msg.delete()
    await callback.message.answer(response, parse_mode="Markdown")
    await callback.answer()
