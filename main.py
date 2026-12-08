
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")

QUESTIONS = [
    ("Transport infratuzilmasi nima?", [
        "Faqat avtomobillar majmuasi",
        "Transport faoliyatini ta'minlovchi obyektlar va tizimlar majmuasi",
        "Faqat temiryo'llar",
        "Faqat aeroportlar"
    ], 1),

    ("Transport infratuzilmasining asosiy maqsadi nima?", [
        "Yuk va yo'lovchilar harakatini ta'minlash",
        "Faqat avtomobil ishlab chiqarish",
        "Savdoni cheklash",
        "Aholi sonini kamaytirish"
    ], 0),

    ("Quyidagilardan qaysi biri transport infratuzilmasiga kiradi?", [
        "Maktab",
        "Kasalxona",
        "Avtomobil yo'llari",
        "Kutubxona"
    ], 2),

    ("Temiryo'l infratuzilmasining asosiy vazifasi nima?", [
        "Havo transportini boshqarish",
        "Yuk va yo'lovchilarni temiryo'l orqali tashish",
        "Suv ta'minotini yaxshilash",
        "Elektr ishlab chiqarish"
    ], 1),

    ("Transport infratuzilmasining iqtisodiy ahamiyati nimada?", [
        "Iqtisodiy aloqalarni rivojlantirishda",
        "Ishlab chiqarishni to'xtatishda",
        "Savdoni kamaytirishda",
        "Mahsulotlarni yo'q qilishda"
    ], 0),

    ("Aeroport transportning qaysi turiga xizmat qiladi?", [
        "Temiryo'l",
        "Avtomobil",
        "Havo",
        "Suv"
    ], 2),

    ("Transport infratuzilmasining muhim xususiyati qaysi?", [
        "Hududlarni o'zaro bog'lash",
        "Harakatni cheklash",
        "Faqat bitta transport turidan foydalanish",
        "Yo'llarni kamaytirish"
    ], 0),

    ("Logistika markazining asosiy vazifasi nima?", [
        "Ta'lim berish",
        "Yuklarni qabul qilish, saqlash va taqsimlash",
        "Tibbiy xizmat ko'rsatish",
        "Uy-joy qurish"
    ], 1),

    ("Transport infratuzilmasi qanday aloqalarni rivojlantiradi?", [
        "Faqat oilaviy aloqalarni",
        "Faqat siyosiy aloqalarni",
        "Iqtisodiy va ijtimoiy aloqalarni",
        "Hech qanday aloqani"
    ], 2),

    ("Avtomobil yo'llarining asosiy vazifasi nima?", [
        "Avtomobillar harakatini ta'minlash",
        "Samolyotlarni boshqarish",
        "Kemalarni ta'mirlash",
        "Poyezdlarni boshqarish"
    ], 0),

    ("Transport infratuzilmasi rivojlanishiga nima ta'sir qiladi?", [
        "Faqat ob-havo",
        "Faqat aholi soni",
        "Faqat avtomobillar rangi",
        "Iqtisodiy, geografik va texnologik omillar"
    ], 3),

    ("Transport tuguni nima?", [
        "Bir nechta transport yo'nalishlari tutashadigan joy",
        "Faqat avtomobil turargohi",
        "Oddiy turar joy",
        "Ishlab chiqarish sexi"
    ], 0),

    ("Transport infratuzilmasida xavfsizlik nima uchun muhim?", [
        "Harakatni murakkablashtirish uchun",
        "Yo'lovchilar va yuklar xavfsizligini ta'minlash uchun",
        "Transport narxini oshirish uchun",
        "Yo'llarni yopish uchun"
    ], 1),

    ("Dengiz portining asosiy vazifasi nima?", [
        "Havo qatnovini boshqarish",
        "Poyezdlarni ta'mirlash",
        "Dengiz orqali yuk va yo'lovchi tashishga xizmat qilish",
        "Avtomobillar ishlab chiqarish"
    ], 2),

    ("Transport infratuzilmasining o'tkazuvchanlik qobiliyati nimani anglatadi?", [
        "Transport vositalarining rangini",
        "Muayyan vaqt ichida o'tkazilishi mumkin bo'lgan transport oqimi miqdorini",
        "Yo'lning qurilgan yilini",
        "Transport narxini"
    ], 1),

    ("Transport infratuzilmasini modernizatsiya qilish nima?", [
        "Eski tizimni butunlay yo'q qilish",
        "Transport harakatini to'xtatish",
        "Transport tizimini zamonaviylashtirish va takomillashtirish",
        "Yo'llarni qisqartirish"
    ], 2),

    ("Transport infratuzilmasi aholiga qanday foyda keltiradi?", [
        "Harakatlanish imkoniyatlarini yaxshilaydi",
        "Ish o'rinlarini kamaytiradi",
        "Hududlarni ajratib qo'yadi",
        "Mahsulotlar yetkazilishini to'xtatadi"
    ], 0),

    ("Intermodal tashish nima?", [
        "Faqat avtomobilda tashish",
        "Faqat samolyotda tashish",
        "Bir nechta transport turidan foydalanib tashish",
        "Faqat piyoda tashish"
    ], 2),

    ("Transport infratuzilmasini saqlash va ta'mirlashdan maqsad nima?", [
        "Transport vositalarini kamaytirish",
        "Infratuzilmaning ishlash holati va xavfsizligini saqlash",
        "Yangi yo'llarni yopish",
        "Yuk tashishni cheklash"
    ], 1),

    ("Rivojlangan transport infratuzilmasining natijasi qaysi?", [
        "Tashish xarajatlarining doimiy oshishi",
        "Hududlar o'rtasidagi aloqalarning uzilishi",
        "Yuk tashishning to'xtashi",
        "Iqtisodiy samaradorlik va hududlararo aloqalarning yaxshilanishi"
    ], 3)
]


async def send_question(update, context):
    quiz = context.user_data["quiz"]
    index = quiz["index"]

    question, options, correct = QUESTIONS[index]

    keyboard = [
        [InlineKeyboardButton(
            f"{chr(65 + i)}) {option}",
            callback_data=f"answer:{index}:{i}"
        )]
        for i, option in enumerate(options)
    ]

    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text=f"📚 Savol {index + 1}/20\n\n{question}",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["quiz"] = {
        "index": 0,
        "score": 0
    }

    keyboard = [[
        InlineKeyboardButton(
            "🚀 Testni boshlash",
            callback_data="begin"
        )
    ]]

    await update.message.reply_text(
        "🎓 TRANSPORT INFRATUZILMASI TESTI\n\n"
        "Mavzu: Transport infratuzilmasining maqsadi "
        "va xususiyatlari.\n\n"
        "Sizga 20 ta test savoli beriladi.\n"
        "Har bir savolda bitta to'g'ri javob mavjud.\n\n"
        "Testni boshlash uchun tugmani bosing!",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def button_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    query = update.callback_query
    await query.answer()

    if query.data == "begin":
        context.user_data["quiz"] = {
            "index": 0,
            "score": 0
        }

        await query.edit_message_text(
            "✅ Test boshlandi! Omad tilaymiz!"
        )

        await send_question(update, context)
        return

    if not query.data.startswith("answer:"):
        return

    quiz = context.user_data.get("quiz")

    if not quiz:
        await query.message.reply_text(
            "Testni boshlash uchun /start bosing."
        )
        return

    _, question_index, selected = query.data.split(":")
    question_index = int(question_index)
    selected = int(selected)

    if question_index != quiz["index"]:
        await query.answer(
            "Bu savolga javob berilgan yoki test tugagan!",
            show_alert=True
        )
        return

    question, options, correct = QUESTIONS[question_index]

    if selected == correct:
        quiz["score"] += 1
        result = "✅ To'g'ri javob!"
    else:
        result = (
            f"❌ Noto'g'ri javob!\n"
            f"To'g'ri javob: {options[correct]}"
        )

    quiz["index"] += 1

    await query.edit_message_text(result)

    if quiz["index"] < len(QUESTIONS):
        await send_question(update, context)

    else:
        score = quiz["score"]
        total = len(QUESTIONS)
        percent = score * 100 // total

        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text=(
                "🏁 TEST YAKUNLANDI!\n\n"
                f"📚 Jami savollar: {total}\n"
                f"✅ To'g'ri javoblar: {score}\n"
                f"❌ Noto'g'ri javoblar: {total - score}\n"
                f"📊 Natija: {percent}%\n\n"
                "Testni qayta ishlashingiz mumkin."
            ),
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton(
                    "🔄 Qayta boshlash",
                    callback_data="begin"
                )]
            ])
        )


def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN topilmadi!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))

    print("Bot ishga tushdi!")

    app.run_polling()


if __name__ == "__main__":
    main()
