import os
import random
from dotenv import load_dotenv
from vkbottle import Bot, BaseStateGroup
from vkbottle.bot import Message


# ========== 1. ПОДКЛЮЧЕНИЕ И НАСТРОЙКА ==========
# Загружаем токен из файла .env
load_dotenv()
TOKEN = os.getenv("MY_TOKEN")

# Создаём бота
bot = Bot(token=TOKEN)


# set() — установить состояние пользователя.
# state_peer — узнать текущее состояние пользователя.
# delete() — удалить состояние пользователя.




class Survey(BaseStateGroup):
    NAME = "name"
    AGE = "age"
    CITY = "city"




@bot.on.message(text="анкета")
async def start_registration(message: Message):
    await bot.state_dispenser.set( #обращаемся к механизму управления состояниями бота.
        message.peer_id, # идентификатор диалога, для которого устанавливаем состояние.
        Survey.NAME # состояние, которое устанавливаем. То есть бот теперь ожидает имя.
    )

    await message.answer("Какой у тебя никнейм?")
# ========== 2. ОБРАБОТЧИКИ (ХЭНДЛЕРЫ) ==========

@bot.on.message(text="отмена")
async def cancel_survey(message: Message):
    await bot.state_dispenser.delete(message.peer_id)
    await message.answer("Анкета отменена!")


@bot.on.message(state=Survey.NAME) # означает, что этот обработчик сработает, когда пользователь находится в состоянии ожидания имени
async def get_name(message: Message):
    await bot.state_dispenser.set(
        message.peer_id,
        Survey.AGE,
        name=message.text
    )
    
    await message.answer("Сколько тебе лет?")

@bot.on.message(state=Survey.AGE)
async def get_age(message: Message):

    if not message.text.isdigit():
        await message.answer("вы неправильно ввели данные!\n"
                             "попробуйте еще раз или напишите отмена, чтобы выйти."
        )
        
        return
    # Он немедленно прекращает выполнение функции.
    # Мы не вызываем set(), не меняем состояние и не удаляем его.
    # Поэтому пользователь остаётся в Survey.AGE и может попробовать снова.
    # Получаем сохранённое имя
    
    name = message.state_peer.payload["name"] # мы достаем имя которое сохранили на предыдущем этапе и сохраняем в payload

    # Переходим к следующему вопросу
    await bot.state_dispenser.set(
        message.peer_id,
        Survey.CITY,
        name=name, # мы снова указываем name=name, потому что хотим сохранить имя при переходе к следующему состоянию.
        age=message.text
    )

    await message.answer("В каком городе ты живёшь?")


@bot.on.message(state=Survey.CITY)
async def get_city(message: Message):

    # Получаем сохранённые ответы
    data = message.state_peer.payload # получает весь набор сохранённых данных.

    name = data["name"] # достаёт имя
    age = data["age"] # достаёт возраст.
    city = message.text

    await message.answer(
        "Анкета заполнена!\n\n"
        f"Имя: {name}\n"
        f"Возраст: {age}\n"
        f"Город: {city}"
    )

    # Завершаем анкету
    await bot.state_dispenser.delete(message.peer_id)


@bot.on.message()
async def hello_handler(message: Message):
    print(f"Пользователь {message.from_id} написал Привет") # Логирование
    await message.answer(message.text)

# @bot.on.message(text="Пока")
# async def bye_handler(message: Message):
#     await message.answer("До свидания!")


# # Бот реагирует на любое из слов в списке
# @bot.on.message(text=["пицца", "пепперони", "сырная"])
# async def pizza_handler(message: Message):
#     await message.answer("Принято! Готовим пиццу 🍕")

# message.
# @bot.on.message()
# async def magic_handler(message: Message):
#     a = message.text.lower()
#     if "привет" in a:
#         await message.answer(f"Мой ответ: ")
#     elif "помощь" in a:
#         await message.answer("йоуу")
    
    
@bot.on.message(text="Привет")
async def magic_handler(message: Message):
    await message.answer("Привет!")


# В аргументах функции мы указываем <password>, чтобы вытащить его из текста
@bot.on.message(text=["слова", "слова",])
async def login_handler(message: Message, password: str):
    if password == "1234":
        await message.answer("Доступ разрешен 🔓")
    else:
        await message.answer("Неверно! Попробуй еще раз 🔒")


# ВАЖНО: Этот обработчик ловит ЛЮБОЕ сообщение (без указания text).
# Поэтому он должен стоять САМЫМ ПОСЛЕДНИМ, иначе он перехватит команды выше!
@bot.on.message()
async def reverse_handler(message: Message):
    # message.text[::-1] переворачивает строку задом наперед
    await message.answer(f"Шпионский перевод: {message.text[::-1]}")


# ========== 3. ЗАПУСК БОТА ==========
if __name__ == "__main__":
    print("🚀 Запуск бота...")
    print("Бот готов принимать сообщения в ВК!")
    bot.run()
    
    
    
# message.text - возвращает сообещние которое написал пользователь
# message.from_id - возвращает id пользователя
# @bot.on.message() - когда тут пусто, он принимает любые сообщения