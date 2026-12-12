from vkbottle import Keyboard, KeyboardButtonColor, Text, Callback

#Обычная клавиатура (inline=False) — это та,
# которая появляется внизу экрана, под полем ввода текста
# (как на старых кнопочных телефонах). Она привязана к чату в целом.


# Inline-клавиатура (inline=True) — это кнопки, которые прикрепляются
# прямо к конкретному сообщению (как кнопки «Подписаться» или «Перейти»
# под постами в каналах). Они исчезают, если сообщение удалить, и не 
# занимают место внизу экрана.


def get_menu_keyboard():
    """Создаёт и возвращает клавиатуру главного меню"""
    keyboard1 = Keyboard(one_time=False, inline=False)

    # Первый ряд
    keyboard1.add(Text("начать"), color=KeyboardButtonColor.PRIMARY)
    keyboard1.add(Text("Помощь"), color=KeyboardButtonColor.SECONDARY)

    # Второй ряд
    keyboard1.row()
    keyboard1.add(Text("Мой ID"), color=KeyboardButtonColor.POSITIVE)
    
    
    
    return keyboard1.get_json()


def get_payload_keyboard():
    # inline=True — обязательно для payload-кнопок
    keyboard = Keyboard(inline=True) 

    # Кнопка "Правила" с payload
    keyboard.add(
        Callback("Правила", payload={"action": "rules"}),
        color=KeyboardButtonColor.PRIMARY
    )
    # Кнопка "Помощь" с payload
    keyboard.add(
        Callback("Помощь", payload={"action": "help"}),
        color=KeyboardButtonColor.SECONDARY
    )
    return keyboard.get_json()