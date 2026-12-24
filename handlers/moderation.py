import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from vkbottle.bot import Bot, Message
from utils.logger import logger
from vkbottle import GroupEventType
from vkbottle.bot import MessageEvent

id = 137336270
stats = {
    "messages": 0,
    "buttons": 0,
    "violations": 0,
    "new_members": 0
}
async def register_handlers(bot: Bot):
    
    
    @bot.on.message(text = "привет")
    async def hello_handler(message: Message):
        stats["message"] = stats["message"] + 1
        print(stats["message"] )
        await message.answer("йоу братан")
        
        
    @bot.on.message(text = "статистика")
    async def hello_handler(message: Message):
        stats["message"] = stats["message"] + 1
        print(stats["message"] )
        if message.from_id == id:
            await message.answer(f"статистика кол. сообщений: {stats["message"]}")
        else:
            await message.answer("доступ вам закрыт")
        
        
    @bot.on.message()
    async def all_handler(message: Message):
        stats["message"] = stats["message"] + 1
        print(stats["message"] )
        await message.answer("не знаю команду")
        