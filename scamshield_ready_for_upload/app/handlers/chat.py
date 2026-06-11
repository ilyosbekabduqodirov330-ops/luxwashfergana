from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from app.states.states import AgronomStates
from app.keyboards.main_menu import get_cancel_keyboard, get_main_menu
from app.ai.gemini_service import gemini_service

router = Router()

@router.message(F.text == "👨‍🌾 AI agronom")
async def start_chat(message: types.Message, state: FSMContext):
    await state.set_state(AgronomStates.chatting_with_ai)
    await message.answer(
        "Men Bog'bon AI agronomi. Savolingizni bering, masalan: 'Pomidor bargi sarg'aymoqda, nima qilish kerak?'",
        reply_markup=get_cancel_keyboard()
    )

@router.message(AgronomStates.chatting_with_ai, F.text)
async def handle_chat_message(message: types.Message, state: FSMContext):
    if message.text == "❌ Bekor qilish":
        await state.clear()
        await message.answer("Suhbat yakunlandi.", reply_markup=get_main_menu())
        return

    # Userga kutib turishni aytish
    await message.bot.send_chat_action(message.chat.id, action="typing")
    
    try:
        # Gemini AI javobi
        response = await gemini_service.get_agronomist_advice(message.text)
        await message.answer(response, reply_markup=get_cancel_keyboard())
    except Exception as e:
        await message.answer("Uzr, savolingizga hozircha javob bera olmayman.")
        print(f"Error in AI chat: {e}")
