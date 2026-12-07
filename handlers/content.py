

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from vkbottle.bot import Bot, Message
from vkbottle import EMPTY_KEYBOARD
import bot_text
from utils.logger import logger
# from keyboards.main_kb import get_main_keyboard
from vkbottle.bot import Bot, Message
import bot_text
from utils.logger import logger

async def register_handlers(bot: Bot):
    

    @bot.on.message()
    async def passport_handler(message: Message):
        # Защита от команд с "/"
        if message.text and message.text.startswith("/"):
            return 

        # if not message.attachments:
        #     logger.info("--- СООБЩЕНИЕ ДОШЛО ДО CONTENT (текст без вложений) ---")
        #     return False
        
        
        # Берём первое вложение и смотрим его тип
        attachment = message.attachments[0]

        if attachment.type == "photo":
            logger.info(f"Пользователь {message.from_id} прислал фото")
            await message.answer("вы прислали фотографию")
        elif attachment.type == "doc":
            logger.info(f"Пользователь {message.from_id} прислал документ")
            await message.answer("вы прислали доки")
        elif attachment.type == "sticker":
            logger.info(f"Пользователь {message.from_id} прислал стикер")
            await message.answer("вы прислали стикер")
        else:
            await message.answer("Это вложение я пока не умею обрабатывать")