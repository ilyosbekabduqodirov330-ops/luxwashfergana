import asyncio
import logging
import sys
import os
from aiohttp import web

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from app.config.config import settings
from app.handlers import start, scam_shield
from app.database.session import async_session, init_db
from app.middlewares.db import DbSessionMiddleware

# Logging setup
logging.basicConfig(level=logging.INFO, stream=sys.stdout)
logger = logging.getLogger(__name__)

async def handle_ping(request):
    return web.Response(text="Bot is running 24/7!")

async def start_dummy_server():
    app = web.Application()
    app.router.add_get('/', handle_ping)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 8000))
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()
    logger.info(f"Dummy web server started on port {port}")

async def main():
    # Initialize Database
    await init_db()
    
    # Bot initialization
    bot = Bot(token=settings.BOT_TOKEN)
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)

    # Setup Middlewares
    dp.update.middleware(DbSessionMiddleware(session_pool=async_session))

    # Include Routers
    dp.include_router(start.router)
    dp.include_router(scam_shield.router)

    # Start dummy server for Render
    await start_dummy_server()

    logger.info("Bot ishga tushmoqda (Polling mode)...")
    
    try:
        # Delete webhook before starting polling
        await bot.delete_webhook(drop_pending_updates=True)
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Bot to'xtatildi")
