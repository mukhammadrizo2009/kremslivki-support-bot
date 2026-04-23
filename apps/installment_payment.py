from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import CallbackContext

def ins_payment(update: Update, context: CallbackContext):
    query = update.callback_query

    query.answer()
    query.edit_message_reply_markup(reply_markup=None)

    bot = context.bot
    user = update.effective_user
    
    keyboard = [
        [InlineKeyboardButton("Orqaga qaytish ⬅️", callback_data='return_back')]
    ]
    
    bot.send_message(
        chat_id = user.id,
        text = 'Installment Payment',
        reply_markup = InlineKeyboardMarkup(keyboard)
    )