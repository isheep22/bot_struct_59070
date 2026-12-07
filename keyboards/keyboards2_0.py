from vkbottle import Keyboard, KeyboardButtonColor, Text, Callback

def get_menu_keyboard():
    """Создаёт и возвращает клавиатуру главного меню"""
    keyboard = Keyboard(one_time=False, inline=False)

    # Первый ряд
    keyboard.add(Text("начать"), color=KeyboardButtonColor.PRIMARY)
    keyboard.add(Text("Помощь"), color=KeyboardButtonColor.SECONDARY)

    # Второй ряд
    keyboard.row()
    keyboard.add(Text("Мой ID"), color=KeyboardButtonColor.POSITIVE)
    keyboard.add(Callback("Правила", payload={"action":"rules"}), 
                 color=KeyboardButtonColor.POSITIVE)
    
    
    return keyboard.get_json()