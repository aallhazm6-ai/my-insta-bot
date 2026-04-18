import telebot
from instagrapi import Client
import time

# --- إعدادات البوت ---
API_TOKEN = '8751584193:AAG4JEw3M9oSGb44Re3bhi93RgwVUKAGuyM'
bot = telebot.TeleBot(API_TOKEN)

# بيانات حساب الإنستغرام اللي هيعمل الفولو
INSTA_USER = '01157329369'
INSTA_PASS = 'qawsQW12##'

@bot.message_handler(commands=['start'])
def send_welcome(message):
    # إنشاء أزرار بسيطة للاختيار
    markup = telebot.types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
    markup.add('1', '5', '10')
    bot.reply_to(message, "يا هلا بيك! اختر عدد المتابعين اللي عايز تبعتهم:", reply_markup=markup)

@bot.message_handler(func=lambda message: message.text in ['1', '5', '10'])
def ask_for_username(message):
    count = message.text
    # بنطلب اليوزر نيم مباشرة عشان مكتبة إنستجرام بتتعامل معاه أسرع
    msg = bot.reply_to(message, f"تمام يا بطل، اخترت {count}. ابعتلي دلوقتي 'يوزر نايم' الحساب اللي عايز تعمله متابعة (مثال: gvia_profit):")
    bot.register_next_step_handler(msg, process_follow)

def process_follow(message):
    target_username = message.text
    bot.reply_to(message, "جاري الدخول للحساب وتنفيذ المهمة... استنى ثواني.")

    cl = Client()
    try:
        # تسجيل الدخول
        cl.login(INSTA_USER, INSTA_PASS)
        
        # تحويل اليوزر لـ ID وعمل المتابعة
        user_id = cl.user_id_from_username(target_username)
        cl.user_follow(user_id)
        
        bot.reply_to(message, f"✅ تمت العملية بنجاح! الحساب {INSTA_USER} تابع دلوقتي {target_username}.")
        
    except Exception as e:
        # لو حصلت مشكلة زي "الباسورد غلط" أو "حسابك اتعمله بلوك"
        bot.reply_to(message, f"❌ حصلت مشكلة تقنية: {str(e)}")

# تشغيل البوت للأبد
print("البوت شغال دلوقتي.. افتح تليجرام وجربه!")
bot.infinity_polling()