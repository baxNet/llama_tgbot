from aiogram import Bot, Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart
from .keyboards import get_dice_keyboard
import asyncio
from .small_groq import SmallGroq as SG

sg = SG()

router = Router()

@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Здравствуйте, с моей помощью вы можете спросить что-нибудь у chatGPT или Llama, бросьте кубик 🎲, чтобы получить тестовые токены",
        reply_markup = await get_dice_keyboard(),
    )



@router.message()
async def bot_answer(message: Message):
    bot_mess = await message.answer(
        text=f'Я думаю...\nПожалуйста, подождите...'
    )
    llama_answer = await sg.llama33_ask(message.text)
    await bot_mess.edit_text(
        text=llama_answer
    )


@router.callback_query(F.data == "roll_dice")
async def process_roll_dice(callback: CallbackQuery):
    # Отправляем стандартный кубик от Telegram
    dice_msg = await callback.message.answer_dice()
    dice_value = dice_msg.dice.value
    await asyncio.sleep(5)
    await callback.message.answer(f"Вам выпало число {dice_value}!")
    # Подтверждаем получение запроса, чтобы убрать часики на кнопке
    await callback.answer()
