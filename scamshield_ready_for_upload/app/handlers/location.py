from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from app.states.states import AgronomStates
from app.keyboards.main_menu import get_location_keyboard, get_main_menu
from app.services.agro_service import agro_service
from app.ai.gemini_service import gemini_service
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.models import User, Location
from sqlalchemy import select

router = Router()

@router.message(F.text.in_(["🌱 Ekin tavsiyasi", "🧪 Sho'rlanish analizi"]))
async def start_location_analysis(message: types.Message, state: FSMContext):
    await state.set_state(AgronomStates.waiting_for_location)
    await message.answer(
        "Hududingizdagi iqlim va tuproqni tahlil qilishimiz uchun joylashuvingizni yuboring. 📍",
        reply_markup=get_location_keyboard()
    )

@router.message(AgronomStates.waiting_for_location, F.location)
async def handle_location(message: types.Message, state: FSMContext, db: AsyncSession):
    lat = message.location.latitude
    lon = message.location.longitude
    
    processing_msg = await message.answer("Ma'lumotlar yig'ilmoqda va tahlil qilinmoqda... 📡")
    
    try:
        # Tashqi API'lardan ma'lumot olish
        climate = await agro_service.get_climate_data(lat, lon)
        soil = await agro_service.get_soil_data(lat, lon)
        
        # Gemini AI orqali tahlil qilish
        result = await gemini_service.analyze_location_data(climate, soil)
        
        # Bazaga saqlash
        stmt = select(User).where(User.telegram_id == message.from_user.id)
        res = await db.execute(stmt)
        user = res.scalar_one()
        
        loc_record = Location(
            user_id=user.id,
            latitude=lat,
            longitude=lon,
            soil_result=result
        )
        db.add(loc_record)
        await db.commit()
        
        await processing_msg.delete()
        await message.answer(result, reply_markup=get_main_menu())
        await state.clear()
        
    except Exception as e:
        await processing_msg.edit_text("Tahlil qilishda xatolik yuz berdi.")
        print(f"Error in location analysis: {e}")

@router.message(F.text == "⬅️ Orqaga")
async def back_to_menu(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer("Asosiy menyu", reply_markup=get_main_menu())
