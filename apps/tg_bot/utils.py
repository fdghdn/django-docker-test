from django.conf import settings
from telebot import types


def is_admin(obj):
    if isinstance(obj, types.Message):  # для обычного сообщения
        return obj.chat.id == int(settings.MAIN_CHAT_ID)
    # для callback
    return obj.message.chat.id == int(settings.MAIN_CHAT_ID)
