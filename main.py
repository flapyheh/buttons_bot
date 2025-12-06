import asyncio
import logging

from aiogram import Dispatcher, Bot
from config.config import load_config, config
from handlers import user, other

async def main() -> None:
    bot_config : config = load_config()
    logging.basicConfig(
        format = '%(asctime)s - %(levelname)s - %(message)s',
        level = bot_config.log_settings.log_level
    )

    bot = Bot(bot_config.bot.token)
    dp = Dispatcher()

    dp.include_router(user.router)
    dp.include_router(other.router)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())