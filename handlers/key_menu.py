import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from vkbottle.bot import Bot, Message
from vkbottle import EMPTY_KEYBOARD

from keyboards.key import get_menu



async def register_handlers(bot: Bot):
    @bot.on.message(text=["меню", "menu", "клава"])
    async def rules_handler(message: Message):
        await message.answer("вот ваше меню", keyboard=get_menu())
        
        
        
        
    @bot.on.message(payload={"cluch": "rules"})
    async def rules_payload(message: Message):

        await message.answer("Правила чата:\n1. Не спамить\n2. Не оскорблять")

    # Ловим кнопку "Помощь" по payload
    @bot.on.message(payload={"action": "help"})
    async def help_payload(message: Message):
       
        await message.answer("Доступные команды: Правила, Помощь, О боте.")

    # Ловим кнопку "О боте" по payload
    @bot.on.message(payload={"action": "about"})
    async def about_payload(message: Message):
       
        await message.answer("Я учебный VK-бот, сделанный на vkbottle.")