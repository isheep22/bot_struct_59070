photo.owner_id - айди пользователя
photo.id - айди фото
photo.sizes - размер фото


photo = None
        for att in message.attachments:
            if att.type == "photo":
                photo = att.photo
                break
        
        if photo:
            await message.answer(
                f"owner_id: {photo.owner_id}\n"
                f"id: {photo.id}\n"
                f"Размеров: {len(photo.sizes)}"
            )