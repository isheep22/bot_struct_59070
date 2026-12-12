import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from vkbottle.bot import Bot, Message
from utils.logger import logger
from keyboards.keyboards2_0 import get_menu_keyboard
from vkbottle import GroupEventType
from vkbottle.bot import MessageEvent


async def register_handlers(bot: Bot):
    
    
    # здесь включаем клаву
    @bot.on.message(text=["меню", "menu"])
    async def rules_handler(message: Message):
        logger.info(f"Пользователь {message.from_id} запросил правила")
        # await message.answer(
        #     "ваше меню команды всерху",
        #     keyboard=get_menu_keyboard()
        # )
    #     await message.answer(
    #     "Дополнительное меню (под сообщением):",
    #     keyboard=get_payload_keyboard()  # новая клавиатура с Callback, inline=True
    # )
    

    # здесь пишем обработчики с пейлауд для клавы
   
        @bot.on.raw_event(GroupEventType.MESSAGE_EVENT, dataclass=MessageEvent, payload={"action": "rules"})
        async def handle_rules_payload(event: MessageEvent):
            # Отправляем ответ и убираем "крутилку" с кнопки
            await event.send_message("Ответ на payload: Правила")
    
        # Обработчик для кнопки "Помощь"
        @bot.on.raw_event(GroupEventType.MESSAGE_EVENT, dataclass=MessageEvent, payload={"action": "help"})
        async def handle_help_payload(event: MessageEvent):
            await event.send_message("Ответ на payload: Помощь")
    
        # Fallback: ловит любой payload, который не подошел под другие, 
        # если в сообщении вообще есть какой-то payload"
        @bot.on.message(func=lambda message: message.payload is not None)
        async def unknown_payload(message: Message):
            await message.answer("Выбери кнопку из меню.")