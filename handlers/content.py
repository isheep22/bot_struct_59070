import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from vkbottle.bot import Bot, Message
import bot_text
from utils.logger import logger

async def register_handlers(bot: Bot):
    

    @bot.on.message()
    async def passport_handler(message: Message):
        # Защита от команд с "/"
        if message.text and message.text.startswith("/"):
            return False

        if not message.attachments:
            logger.info("--- СООБЩЕНИЕ ДОШЛО ДО CONTENT (текст без вложений) ---")
            return False
        
        
        # Берём первое вложение и смотрим его тип
        attachment = message.attachments[0]

        if attachment.type == "photo":
            logger.info(f"Пользователь {message.from_id} прислал фото")
            await message.answer(bot_text.THIS_IS_PHOTO)
        elif attachment.type == "doc":
            logger.info(f"Пользователь {message.from_id} прислал документ")
            await message.answer(bot_text.THIS_IS_DOC)
        elif attachment.type == "sticker":
            logger.info(f"Пользователь {message.from_id} прислал стикер")
            await message.answer(bot_text.THIS_IS_STICKER)
        else:
            await message.answer("Это вложение я пока не умею обрабатывать")