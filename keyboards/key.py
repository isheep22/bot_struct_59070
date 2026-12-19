from vkbottle import Keyboard, KeyboardButtonColor, Text
import random
# •	PRIMARY (синий) — основные действия.
# •	SECONDARY (серый) — второстепенные.
# •	POSITIVE (зеленый) — согласие, начало, оплата.
# •	NEGATIVE (красный) — удаление, отмена, блокировка


def get_menu():
    keyboard = Keyboard(one_time=True, inline=False)

    keyboard.add(Text("начать"), color = KeyboardButtonColor.NEGATIVE)
    keyboard.add(Text("помощь"), color = KeyboardButtonColor.SECONDARY)


    keyboard.row()

    keyboard.add(Text("мой ID"), color = KeyboardButtonColor.POSITIVE)
    keyboard.add(Text("тест"), color = KeyboardButtonColor.NEGATIVE)
    
    keyboard.row()
    
    keyboard.add(Text("🥲😏🙄помощь🥲😏🙄", payload={"cluch": "rules"}), color=KeyboardButtonColor.PRIMARY)
    keyboard.add(Text("Помощь", payload={"action": "help"}), color=KeyboardButtonColor.SECONDARY)

    # Второй ряд 
    keyboard.row()
    keyboard.add(Text("О боте", payload={"action": "about"}), color=KeyboardButtonColor.POSITIVE)
    
    
    
    return keyboard.get_json()

