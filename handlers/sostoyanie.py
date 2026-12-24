
from vkbottle import BaseStateGroup
from vkbottle.bot import Bot, Message


class Survey(BaseStateGroup):
    NAME = "name"
    AGE = "age"
    CITY = "city"


async def register_handlers(bot: Bot):

    @bot.on.message(text="анкета")
    async def start_registration(message: Message):
        await bot.state_dispenser.set(
            message.peer_id,
            Survey.NAME
        )

        await message.answer("Какой у тебя никнейм?")
        
    @bot.on.message(text="отмена")
    async def cancel_survey(message: Message):
        await bot.state_dispenser.delete(message.peer_id)
        await message.answer("Анкета отменена!")


    @bot.on.message(state=Survey.NAME)
    async def get_name(message: Message):
        await bot.state_dispenser.set(
            message.peer_id,
            Survey.AGE,
            name=message.text
        )

        await message.answer("Сколько тебе лет?")

    @bot.on.message(state=Survey.AGE)
    async def get_age(message: Message):
        name = message.state_peer.payload["name"]

        await bot.state_dispenser.set(
            message.peer_id,
            Survey.CITY,
            name=name,
            age=message.text
        )

        await message.answer("В каком городе ты живёшь?")

    @bot.on.message(state=Survey.CITY)
    async def get_city(message: Message):
        data = message.state_peer.payload

        name = data["name"]
        age = data["age"]
        city = message.text

        await message.answer(
            "Анкета заполнена!\n\n"
            f"Имя: {name}\n"
            f"Возраст: {age}\n"
            f"Город: {city}"
        )

        await bot.state_dispenser.delete(message.peer_id)