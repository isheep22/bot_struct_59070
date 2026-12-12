from vkbottle import Keyboard, KeyboardButtonColor, Text

# •	PRIMARY (синий) — основные действия.
# •	SECONDARY (серый) — второстепенные.
# •	POSITIVE (зеленый) — согласие, начало, оплата.
# •	NEGATIVE (красный) — удаление, отмена, блокировка


def get_menu():
    keyboard = Keyboard(one_time=False, inline=False)

    keyboard.add(Text("начать"), color = KeyboardButtonColor.NEGATIVE)
    keyboard.add(Text("помощь"), color = KeyboardButtonColor.SECONDARY)


    keyboard.row()

    keyboard.add(Text("мой ID"), color = KeyboardButtonColor.POSITIVE)
    keyboard.add(Text("тест"), color = KeyboardButtonColor.NEGATIVE)
    
    return keyboard.get_json()