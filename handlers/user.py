from aiogram import Router

from aiogram.types import Message
from aiogram.filters import Command, CommandStart

from lexicon.lexicon import LEXICON_RU

router = Router()

@router.message(CommandStart())
async def StartHandler(message : Message):
    await message.answer(LEXICON_RU['/start'])

@router.message(Command('help'))
async def HelpHandler(message : Message):
    await message.answer(LEXICON_RU['/help'])