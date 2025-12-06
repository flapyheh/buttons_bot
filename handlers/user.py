from aiogram import Router, F

from aiogram.types import Message
from aiogram.filters import Command, CommandStart

from handlers import buttons
from lexicon.lexicon import LEXICON_RU

router = Router()

@router.message(CommandStart())
async def StartHandler(message : Message):
    await message.answer(
        LEXICON_RU['/start'],
        reply_markup=buttons.keyboard
    )

@router.message(Command('help'))
async def HelpHandler(message : Message):
    await message.answer(LEXICON_RU['/help'], reply_markup=buttons.kb_builder.as_markup(resize_keyboard=True, one_time_keyboard=True))

@router.message(Command('key'))
async def KeyboardHandler(message : Message):
    await message.answer(LEXICON_RU['/help'], reply_markup=buttons.kb_builder_1.as_markup(resize_keyboard=True, one_time_keyboard=True))

@router.message(Command('quiz'))
async def QuizHandler(message : Message):
    await message.answer(LEXICON_RU['quiz'], reply_markup=buttons.kb_builder_2.as_markup(resize_keyboard=True, one_time_keyboard=True))

@router.message(Command('web'))
async def WebHandler(message : Message):
    await message.answer(LEXICON_RU['web'], reply_markup=buttons.web_keyboard)

@router.message(F.text.lower() == 'да')
async def YesHandler(message : Message):
    await message.answer(LEXICON_RU['Yes'])

@router.message(F.text.lower() == 'нет')
async def NoHandler(message : Message):
    await message.answer(LEXICON_RU['No'])

# Этот хэндлер будет срабатывать на выбор пользователя из списка
@router.message(F.user_shared)
async def process_user_shared(message: Message):
    print(message.model_dump_json(indent=4, exclude_none=True))


# Этот хэндлер будет срабатывать на выбор пользователей из списка
@router.message(F.users_shared)
async def process_users_shared(message: Message):
    print(message.model_dump_json(indent=4, exclude_none=True))


# Этот хэндлер будет срабатывать на выбор чата из списка
@router.message(F.chat_shared)
async def process_chat_shared(message: Message):
    print(message.model_dump_json(indent=4, exclude_none=True))

@router.message(F.poll)
async def process_poll(message: Message):
    print(message.model_dump_json(indent=4, exclude_none=True))