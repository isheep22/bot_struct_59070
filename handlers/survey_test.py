
from vkbottle import BaseStateGroup
from vkbottle.bot import Bot, Message


# class Survey(BaseStateGroup):
#     NAME = "name"
#     AGE = "age"
#     CITY = "city"


# async def register_handlers(bot: Bot):

#     @bot.on.message(text="анкета")
#     async def start_registration(message: Message):
#         await bot.state_dispenser.set(
#             message.peer_id,
#             Survey.NAME
#         )

#         await message.answer("Какой у тебя никнейм?")

#     @bot.on.message(state=Survey.NAME)
#     async def get_name(message: Message):
#         await bot.state_dispenser.set(
#             message.peer_id,
#             Survey.AGE,
#             name=message.text
#         )

#         await message.answer("Сколько тебе лет?")

#     @bot.on.message(state=Survey.AGE)
#     async def get_age(message: Message):
#         name = message.state_peer.payload["name"]

#         await bot.state_dispenser.set(
#             message.peer_id,
#             Survey.CITY,
#             name=name,
#             age=message.text
#         )

#         await message.answer("В каком городе ты живёшь?")

#     @bot.on.message(state=Survey.CITY)
#     async def get_city(message: Message):
#         data = message.state_peer.payload

#         name = data["name"]
#         age = data["age"]
#         city = message.text

#         await message.answer(
#             "Анкета заполнена!\n\n"
#             f"Имя: {name}\n"
#             f"Возраст: {age}\n"
#             f"Город: {city}"
#         )

#         await bot.state_dispenser.delete(message.peer_id)
        
        















# # код с проверками: 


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


    # Выход из анкеты
    @bot.on.message(text="отмена")
    async def cancel_survey(message: Message):
        await bot.state_dispenser.delete(message.peer_id)
        await message.answer("Анкета отменена!")


    # Ввод имени
    @bot.on.message(state=Survey.NAME)
    async def get_name(message: Message):

        if message.text is None:
            await message.answer("Введите свой никнейм текстом!")
            return

        name = message.text

        if name == "":
            await message.answer("Вы ничего не ввели! Напишите свой никнейм.")
            return

        if name.isdigit():
            await message.answer("Никнейм не должен состоять только из цифр!")
            return

        if len(name) < 2:
            await message.answer("Слишком короткий никнейм! Минимум 2 символа.")
            return

        if len(name) > 20:
            await message.answer("Слишком длинный никнейм! Максимум 20 символов.")
            return

        await bot.state_dispenser.set(
            message.peer_id,
            Survey.AGE,
            name=name
        )

        await message.answer("Сколько тебе лет?")


    # Ввод возраста
    @bot.on.message(state=Survey.AGE)
    async def get_age(message: Message):

        try:
            age = int(message.text)
        except:
            await message.answer("Нужно ввести возраст цифрами!")
            return

        if age < 0:
            await message.answer("Такого возраста не существует!")
            return

        if age < 18:
            await message.answer("Ещё слишком рано! Тебе должно быть 18 лет или больше.")
            return

        if age > 30:
            await message.answer("Вы слишком стар!")
            return

        name = message.state_peer.payload["name"]

        await bot.state_dispenser.set(
            message.peer_id,
            Survey.CITY,
            name=name,
            age=age
        )

        await message.answer("В каком городе ты живёшь?")


    # Ввод города
    @bot.on.message(state=Survey.CITY)
    async def get_city(message: Message):

        if message.text is None:
            await message.answer("Введите название города текстом!")
            return

        city = message.text.strip()

        if city == "":
            await message.answer("Вы ничего не ввели! Напишите название города.")
            return

        if city.isdigit():
            await message.answer("Название города не должно состоять только из цифр!")
            return

        if len(city) < 2:
            await message.answer("Слишком короткое название города! Минимум 2 символа.")
            return

        if len(city) > 30:
            await message.answer("Слишком длинное название города! Максимум 30 символов.")
            return

        data = message.state_peer.payload

        name = data["name"]
        age = data["age"]

        await message.answer(
            "Анкета заполнена!\n\n"
            f"Имя: {name}\n"
            f"Возраст: {age}\n"
            f"Город: {city}"
        )

        await bot.state_dispenser.delete(message.peer_id)
