import aiohttp
from loguru import logger

class AgroService:
    async def get_climate_data(self, lat: float, lon: float) -> dict:
        """
        Fetches current weather and climate data from Open-Meteo.
        """
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&hourly=temperature_2m,relative_humidity_2m,precipitation,soil_temperature_0_to_7cm,soil_moisture_0_to_7cm"
        
        async with aiohttp.ClientSession() as session:
            try:
                async with session.get(url) as response:
                    if response.status == 200:
                        return await response.json()
                    logger.error(f"Open-Meteo API error: {response.status}")
            except Exception as e:
                logger.exception("Failed to fetch climate data")
        return {}

    async def get_soil_data(self, lat: float, lon: float) -> dict:
        """
        Fetches soil properties. Using a simplified approach or mock as 
        free global soil APIs can be restrictive.
        """
        # Note: In a real-world scenario, you'd use SoilGrids or similar.
        # For this demonstration, we'll return common parameters.
        return {
            "type": "Seryozem (Grey soil)",
            "salinity": "Low to Moderate",
            "ph": 7.5,
            "organic_matter": "1.2%"
        }

agro_service = AgroService()
