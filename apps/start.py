from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup, ReplyKeyboardRemove
from telegram.ext import CallbackContext

def start(update: Update, context: CallbackContext):
    bot = context.bot
    user = update.effective_user
    
    text_1 = "🤖Assalomu alaykum! Men Krem Slivkining qo'llab-quvvatlash botiman.\n🤖Здравствуйте! Я бот поддержки Krem Slivki."
    text_2 = "Iltimos, xizmatini yaxshilash uchun telefon raqamingiz biz bilan bo'lishing!🙃"

    keyboard = [
            KeyboardButton("Raqamimni ulashish!📞", request_contact=True),
        ]
    
    bot.send_message(
        chat_id = user.id,
        text = str(text_1)
    )
    
    bot.send_message(
        chat_id = user.id,
        text = str(text_2),
        reply_markup = ReplyKeyboardMarkup(
            keyboard=[keyboard],
            one_time_keyboard=True,
            resize_keyboard=True
        )
    )
    
def contact_callback(update: Update, context: CallbackContext):
    bot = context.bot
    contact = update.effective_message.contact
    phone = contact.phone_number
    user_id = contact.user_id

    update.message.reply_text(
        f"Rahmat! Raqamingiz qabul qilindi!😇\nСпасибо! Ваш номер получен!😇\n☎️{phone}",
        reply_markup=ReplyKeyboardRemove()
    )
    
    text = "Sizga qanday yordam bera olaman?☺️\n\
Sizga qaysi til ma'qul?\n\n\
Чем я могу вам помочь?☺️\n\
Какой язык программирования вы предпочитаете?"
    
    keyboard = [
        [InlineKeyboardButton("Uzbek 🇺🇿", callback_data='uz'), InlineKeyboardButton("Rus 🇷🇺", callback_data='ru')]
    ]
    bot.send_message(
        chat_id = user_id,
        text = str(text),
        reply_markup = InlineKeyboardMarkup(keyboard)
    )