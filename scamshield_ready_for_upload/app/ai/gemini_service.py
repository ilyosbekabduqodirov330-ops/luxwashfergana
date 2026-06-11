import google.generativeai as genai
from app.config.config import settings
import PIL.Image
import io

class GeminiService:
    def __init__(self):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        self.chat_model = genai.GenerativeModel('gemini-1.5-pro')

    async def identify_disease(self, image_bytes: bytes) -> str:
        """
        Identifies plant disease from an image.
        """
        image = PIL.Image.open(io.BytesIO(image_bytes))
        
        prompt = """
        Sen professional agronom va o'simliklar patologi mutaxassisisan. 
        Ushbu rasmdagi o'simlikni va undagi kasallikni aniqla.
        Javobni quyidagi formatda O'zbek tilida ber:
        
        1. O'simlik nomi: [Nomi]
        2. Kasallik/Muammo: [Nomi]
        3. Xavf darajasi: [Past/O'rta/Yuqori]
        4. Tavsif: [Qisqacha tushuntirish]
        5. Davolash choralari: [Bosqichma-bosqich tavsiyalar]
        
        Agar rasmda o'simlik bo'lmasa, bu haqda muloyimlik bilan xabar ber.
        """
        
        response = await self.model.generate_content_async([prompt, image])
        return response.text

    async def get_agronomist_advice(self, user_query: str, chat_history: list = None) -> str:
        """
        Provides professional agronomist advice via chat.
        """
        system_prompt = "Sen 'Bog'bon AI' botining professional agronomi hisoblanasan. Foydalanuvchilarga qishloq xo'jaligi, ekinlar, o'g'itlar va sug'orish bo'yicha aniq, professional va O'zbek tilida maslahat berasan. Javoblaring qisqa va tushunarli bo'lsin."
        
        # Simple chat implementation
        chat = self.chat_model.start_chat(history=chat_history or [])
        response = await chat.send_message_async(f"{system_prompt}\n\nFoydalanuvchi savoli: {user_query}")
        return response.text

    async def analyze_location_data(self, climate_data: dict, soil_data: dict) -> str:
        """
        Analyzes climate and soil data to provide crop recommendations.
        """
        prompt = f"""
        Quyidagi ma'lumotlar asosida ushbu hudud uchun qishloq xo'jaligi tavsiyalarini ber:
        
        Iqlim ma'lumotlari: {climate_data}
        Tuproq ma'lumotlari: {soil_data}
        
        Javobda quyidagilar bo'lsin:
        - Qaysi ekinlar eng mos keladi?
        - Ekish uchun eng yaxshi vaqt.
        - Sug'orish rejimi bo'yicha tavsiya.
        - Tuproqni yaxshilash choralari (agar kerak bo'lsa).
        
        Javobni professional O'zbek tilida yoz.
        """
        
        response = await self.model.generate_content_async(prompt)
        return response.text

gemini_service = GeminiService()
