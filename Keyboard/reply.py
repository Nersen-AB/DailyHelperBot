from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup

main = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='⛅️Weather'),KeyboardButton(text='🐈Cats')],
        [KeyboardButton(text='⚙️Options')]
    ],
    resize_keyboard=True,
    input_field_placeholder='Choose options...'
)
rec = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Help', url='https://youtube.com'),]
])