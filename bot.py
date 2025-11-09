from telebot import TeleBot, types

# Token
TOKEN = "8553621969:AAGH32wPaIbS53K2uD1lXwXx5VIfkhufcG8"
bot = TeleBot(TOKEN)

# Admin ID (@omadbek_xoshimov)
ADMIN_ID = 7465604493

# Sticker ID lari (o'zingizning stikerlaringizni qo'shing)
STICKERS = {
    "welcome": "CAACAgIAAxkBAAEL...",  # Xush kelibsiz stikeri
    "success": "CAACAgIAAxkBAAEL...",  # Muvaffaqiyatli stikeri
    "cancel": "CAACAgIAAxkBAAEL...",   # Bekor qilish stikeri
    "waiting": "CAACAgIAAxkBAAEL...",  # Kutish stikeri
    "error": "CAACAgIAAxkBAAEL...",    # Xato stikeri
    "thanks": "CAACAgIAAxkBAAEL...",   # Rahmat stikeri
    "contact": "CAACAgIAAxkBAAEL...",  # Kontakt stikeri
    "driver": "CAACAgIAAxkBAAEL...",   # Haydovchi stikeri
    "package": "CAACAgIAAxkBAAEL...",  # Posilka stikeri
    "help": "CAACAgIAAxkBAAEL...",     # Yordam stikeri
    "passenger": "CAACAgIAAxkBAAEL...", # Yo'lovchi stikeri
    "route": "CAACAgIAAxkBAAEL...",    # Yo'nalish stikeri
    "people": "CAACAgIAAxkBAAEL...",   # Kishi soni stikeri
    "phone": "CAACAgIAAxkBAAEL...",    # Telefon stikeri
    "confirmation": "CAACAgIAAxkBAAEL..." # Tasdiqlash stikeri
}

# Foydalanuvchi ma'lumotlari (vaqtinchalik)
user_data = {}

# Stiker yuborish funksiyasi
def send_sticker(chat_id, sticker_type):
    try:
        if sticker_type in STICKERS and STICKERS[sticker_type]:
            bot.send_sticker(chat_id, STICKERS[sticker_type])
    except Exception as e:
        print(f"Sticker yuborishda xato: {e}")

# Asosiy menyu
def get_main_menu():
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    markup.add(
        types.KeyboardButton("🚖 Yo'lovchi"),
        types.KeyboardButton("👨‍💼 Haydovchi"),
        types.KeyboardButton("📦 Posilka"),
        types.KeyboardButton("❓ Yordam")
    )
    return markup

# /start
@bot.message_handler(commands=['start'])
def start(message):
    user_first = message.from_user.first_name or "Do'st"
    welcome = (
        f"👋 Salom, *{user_first}*! 🚖 Farg'ona — Beshariq Taksi ga xush kelibsiz! 🌟\n\n"
        "Biz bilan sayohat, posilka va xizmatlar qulay! Variantni tanlang:👇"
    )
    send_sticker(message.chat.id, "welcome")
    bot.send_message(message.chat.id, welcome, reply_markup=get_main_menu(), parse_mode="Markdown")

# Yo'lovchi bo'limi
@bot.message_handler(func=lambda m: m.text == "🚖 Yo'lovchi")
def passenger_handler(message):
    send_sticker(message.chat.id, "passenger")
    markup = types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True)
    markup.add("📍 Beshariq → Farg'ona", "📍 Farg'ona → Beshariq", "❌ Bekor qilish")
    bot.send_message(message.chat.id, "🗺️ *Yo'nalishni tanlang:*", reply_markup=markup, parse_mode="Markdown")

# Yo'nalish tanlash
@bot.message_handler(func=lambda m: m.text in ["📍 Beshariq → Farg'ona", "📍 Farg'ona → Beshariq"])
def route_handler(message):
    send_sticker(message.chat.id, "route")
    user_data[message.chat.id] = {"route": message.text, "step": "people"}
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    markup.add("👤 1 kishi", "👥 2 kishi", "👥 3 kishi", "👥 4 kishi", "❌ Bekor qilish")
    bot.send_message(message.chat.id, "👥 *Nechta kishi bor?*", reply_markup=markup, parse_mode="Markdown")

# Kishi soni tanlash
@bot.message_handler(func=lambda m: m.text in ["👤 1 kishi", "👥 2 kishi", "👥 3 kishi", "👥 4 kishi"])
def people_handler(message):
    send_sticker(message.chat.id, "people")
    user_data[message.chat.id]["people"] = message.text
    user_data[message.chat.id]["step"] = "contact"
    markup = types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True)
    contact_btn = types.KeyboardButton("📞 Telefonimni ulashish", request_contact=True)
    markup.add(contact_btn, "❌ Bekor qilish")
    bot.send_message(
        message.chat.id,
        "📞 *Telefoningizni ulashing — haydovchi sizga qo'ng'iroq qiladi!* 📲",
        reply_markup=markup,
        parse_mode="Markdown"
    )

# Bekor qilish
@bot.message_handler(func=lambda m: m.text == "❌ Bekor qilish")
def cancel_handler(message):
    send_sticker(message.chat.id, "cancel")
    user_data.pop(message.chat.id, None)
    bot.send_message(message.chat.id, "❌ *Amal bekor qilindi.*", reply_markup=get_main_menu(), parse_mode="Markdown")

# Haydovchi bo'limi
@bot.message_handler(func=lambda m: m.text == "👨‍💼 Haydovchi")
def driver_handler(message):
    send_sticker(message.chat.id, "driver")
    bot.send_message(message.chat.id, "👨‍💼 *Haydovchi bo'lib ro'yxatdan o'tish — tez orada qo'shiladi!* 🚗", parse_mode="Markdown")

# Posilka bo'limi
@bot.message_handler(func=lambda m: m.text == "📦 Posilka")
def package_handler(message):
    send_sticker(message.chat.id, "package")
    bot.send_message(message.chat.id, "📦 *Posilka jo'natish xizmati tez orada ishga tushadi!* 🚚", parse_mode="Markdown")

# Yordam bo'limi
@bot.message_handler(func=lambda m: m.text == "❓ Yordam")
def help_handler(message):
    send_sticker(message.chat.id, "help")
    bot.send_message(message.chat.id, "❓ *Savolingiz bormi? Yozing — javob beramiz!* 💬", parse_mode="Markdown")

# Kontakt handler
@bot.message_handler(content_types=['contact'])
def contact_handler(message):
    chat_id = message.chat.id
    phone = message.contact.phone_number
    name = message.contact.first_name or "Foydalanuvchi"

    # Faqat Yo'lovchi buyurtmasi bo'lsa
    if chat_id in user_data and user_data[chat_id].get("step") == "contact":
        data = user_data[chat_id]

        # Admin yoki bazaga yuborish
        info = (
            f"🆕 *YANGI BUYURTMA* 🆕\n\n"
            f"👤 *Ismi:* {name}\n"
            f"📍 *Yo'nalish:* {data['route']}\n"
            f"👥 *Kishi soni:* {data['people']}\n"
            f"📞 *Telefon:* {phone}\n"
            f"🆔 *Chat ID:* `{chat_id}`"
        )
        if ADMIN_ID:
            try:
                send_sticker(ADMIN_ID, "confirmation")
                bot.send_message(ADMIN_ID, info, parse_mode="Markdown")
            except:
                pass

        # Foydalanuvchiga tasdiq
        send_sticker(chat_id, "success")
        bot.send_message(
            chat_id,
            "✅ *Buyurtmangiz qabul qilindi!*\n\n"
            "🚗 Haydovchi tez orada sizga qo'ng'iroq qiladi. \n"
            "📞 Qo'ng'iroqni kutib turing! \n\n"
            "🎉 Rahmat! 👍",
            reply_markup=get_main_menu(),
            parse_mode="Markdown"
        )

        # Ma'lumotlarni tozalash
        user_data.pop(chat_id, None)

    else:
        # Agar boshqa joydan kontakt kelsa
        send_sticker(chat_id, "thanks")
        bot.send_message(chat_id, "🙏 Rahmat! Telefoningiz qabul qilindi. ✅", reply_markup=get_main_menu(), parse_mode="Markdown")

# Noto'g'ri xabarlar uchun
@bot.message_handler(func=lambda m: True)
def default_handler(message):
    send_sticker(message.chat.id, "error")
    bot.send_message(message.chat.id, "⚠️ Iltimos, menyudan biror tugmani tanlang yoki /start ni bosing. 👇", parse_mode="Markdown")

# Botni ishga tushirish
if __name__ == "__main__":
    print("Bot ishga tushdi...")
    bot.infinity_polling()