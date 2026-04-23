from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import CallbackContext

def choise_problem(update: Update, context: CallbackContext):
    query = update.callback_query

    query.answer()
    query.edit_message_reply_markup(reply_markup=None)
    
    bot = context.bot
    user = update.effective_user
    keyboard = [
        [InlineKeyboardButton("Buyurtmani yetkazib berish📦", callback_data='delivery')],
        [InlineKeyboardButton("Buyurtmani o'zgartirish🗂", callback_data='edit_order')],
        [InlineKeyboardButton("Buyurtmani bekor qilish❌", callback_data='reject_order')],
        [InlineKeyboardButton("Nasiya muddatli to'lovi⏳", callback_data='installment_payment')],
        [InlineKeyboardButton("Menda boshqa muammo♻️", callback_data='another_problem')]
    ]
    bot.send_message(
        chat_id = user.id,
        text = "Muammolardan birini tanlashingiz mumkin😊",
        reply_markup = InlineKeyboardMarkup(keyboard)
    )
    
def choise_problem_ru(update: Update, context: CallbackContext):
    query = update.callback_query

    query.answer()
    query.edit_message_reply_markup(reply_markup=None)

    bot = context.bot
    user = update.effective_user
    
    bot.send_message(
        chat_id = user.id,
        text = "Russian"
    )