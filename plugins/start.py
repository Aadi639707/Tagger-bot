from pyrogram import Client, filters, enums
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from loader import app
from utils import apply_font, get_start_text, HELP_TEXT, get_start_buttons, get_help_buttons
import html

@app.on_message(filters.command("start") & filters.private)
async def start_msg(client, message):
    await message.reply_photo(
        photo="https://files.catbox.moe/1bsato.jpg",
        caption=get_start_text(message.from_user.first_name),
        reply_markup=get_start_buttons((await client.get_me()).username),
        parse_mode=enums.ParseMode.HTML
    )

@app.on_message(filters.command("help") & (filters.private | filters.group))
async def help_cmd(client, message):
    await message.reply_text(HELP_TEXT, parse_mode=enums.ParseMode.HTML)

@app.on_callback_query(filters.regex("^help_menu$"))
async def help_menu_cb(client, callback_query: CallbackQuery):
    await callback_query.message.edit_caption(caption=HELP_TEXT, reply_markup=get_help_buttons(), parse_mode=enums.ParseMode.HTML)
    await callback_query.answer()

@app.on_callback_query(filters.regex("^start_menu$"))
async def start_menu_cb(client, callback_query: CallbackQuery):
    await callback_query.message.edit_caption(caption=get_start_text(callback_query.from_user.first_name), reply_markup=get_start_buttons((await client.get_me()).username), parse_mode=enums.ParseMode.HTML)
    await callback_query.answer()
  
