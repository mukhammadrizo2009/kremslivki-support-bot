from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackQueryHandler

from core.config import Config

from apps.start import start, contact_callback
from apps.get_problem import choise_problem, choise_problem_ru

from apps.another_problem import another_problem
from apps.delivery import delivery
from apps.edit_order import edit_order
from apps.installment_payment import ins_payment
from apps.reject_order import reject_order

def main() -> None:
    
    updater = Updater(Config.BOT_TOKEN)
    dispatcher = updater.dispatcher
    
    dispatcher.add_handler(CommandHandler("start", start))
    dispatcher.add_handler(MessageHandler(Filters.contact, contact_callback))
    
    dispatcher.add_handler(CallbackQueryHandler(choise_problem, pattern="^uz"))
    dispatcher.add_handler(CallbackQueryHandler(choise_problem_ru, pattern="^ru"))
    
    dispatcher.add_handler(CallbackQueryHandler(delivery, pattern="^delivery"))
    dispatcher.add_handler(CallbackQueryHandler(edit_order, pattern="^edit_order"))
    dispatcher.add_handler(CallbackQueryHandler(reject_order, pattern="^reject_order"))
    dispatcher.add_handler(CallbackQueryHandler(ins_payment, pattern="^installment_payment"))
    dispatcher.add_handler(CallbackQueryHandler(another_problem, pattern="^another_problem"))
    dispatcher.add_handler(CallbackQueryHandler(choise_problem, pattern="^return_back"))
    
    updater.start_polling()
    updater.idle()
    
if __name__ == "__main__":
    main()