import asyncio

from vkbottle import Bot



from config import TOKEN
from utils.logger import setup_logger
from bot_text import LOG_BOT_STARTED
from handlers import key_menu


async def main():
    logger = setup_logger(__name__)
    bot = Bot(token=TOKEN)
    key_menu.register_handlers(bot)
   
   

    # ВАЖНО: fallback содержит catch-all хэндлер без text.
    # Он должен регистрироваться СТРОГО ПОСЛЕДНИМ, иначе перехватит остальные команды.
   

    logger.info(LOG_BOT_STARTED)
    await bot.run_polling()


if __name__ == "__main__":
    asyncio.run(main())