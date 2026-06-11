from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from app.states.states import AgronomStates
from app.keyboards.main_menu import get_cancel_keyboard, get_main_menu
from app.ai.gemini_service import gemini_service
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.models import User, Analysis
from sqlalchemy import select
import os

router = Router()

@router.message(F.text == "🔍 Kasallik aniqlash")
async def start_disease_detection(message: types.Message, state: FSMContext):
    await state.set_state(AgronomStates.waiting_for_disease_image)
    await message.answer(
        "Iltimos, o'simlikning kasallangan qismi (masalan, bargi) rasmini yuboring. 📸",
        reply_markup=get_cancel_keyboard()
    )

@router.message(AgronomStates.waiting_for_disease_image, F.photo)
async def handle_disease_image(message: types.Message, state: FSMContext, db: AsyncSession, bot):
    # Progress xabari
    processing_msg = await message.answer("Rasm tahlil qilinmoqda, iltimos kuting... ⏳")
    
    try:
        # Rasmni yuklab olish
        photo = message.photo[-1]
        file = await bot.get_file(photo.file_id)
        
        # In-memory download
        file_io = await bot.download_file(file.file_path)
        image_bytes = file_io.read()
        
        # Gemini AI tahlili
        result = await gemini_service.identify_disease(image_bytes)
        
        # Bazaga saqlash
        stmt = select(User).where(User.telegram_id == message.from_user.id)
        res = await db.execute(stmt)
        user = res.scalar_one()
        
        analysis = Analysis(
            user_id=user.id,
            ai_result=result
        )
        db.add(analysis)
        await db.commit()
        
        await processing_msg.delete()
        await message.answer(result, reply_markup=get_main_menu())
        await state.clear()
        
    except Exception as e:
        await processing_msg.edit_text("Xatolik yuz berdi. Iltimos, qaytadan urinib ko'ring.")
        print(f"Error in disease detection: {e}")

@router.message(F.text == "❌ Bekor qilish")
async def cancel_handler(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer("Amaliyot bekor qilindi.", reply_markup=get_main_menu())
