import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, ReplyKeyboardRemove
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackContext, CallbackQueryHandler

# Словник вправ для різних груп м'язів
exercises = {
    "Грудні м'язи": [
        {"exercise": "Жим штанги лежачи", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Жим штанги лежачи широким", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Жим штанги в сміті", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Жим гантелей під кутом", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Жим гантелей на прямій лавці", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Бруси", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Бруси широким", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Віджимання вузьким", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Батерфляй", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Пуловер на горизонтальній лавці", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Пуловер в кросовері", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"}
    ],
    "Спина": [
        {"exercise": "Підтягування", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Горизонтальний блок", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Вертикальний блок", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Гіперекстензія", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Тяга важілем", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Тяга до поясу", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Тяга ручками двома руками", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Віджимання широким", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Станова тяга", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"}
    ],
    "Ноги": [
        {"exercise": "Присяд зі штангою", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Платформа", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Розгибання", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Згибання", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Випади", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Тяга до підлоги", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Станова тяга", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"}
    ],
    "Плечі": [
        {"exercise": "Жим штанги сидячи на плечі", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Жим штанги стоячи", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Жим гантелей на плечі", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Махи в сторони", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Махи гантелей вперед", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Зворотній батерфляй", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Тренажер-хамер", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"}
    ],
    "Прес": [
        {"exercise": "Скручування", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Підйом ніг у висі", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Планка", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Бічні скручування", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Доріжка", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"}
    ],
    "Біцепс": [
        {"exercise": "Підйом штанги на біцепс", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Гантелі з проворотом", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Гантелі - молоти", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Метал. ручка знизу догори", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Мотузки знизу догори", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Тренажер Скотта", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Біцепс штанга у стіни", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"}
    ],
    "Трицепс": [
        {"exercise": "Французький жим", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Метал. ручка від верху до низу", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Мотузки від верху до низу", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Мотузки з-за голови", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Жим штанги лежачи вузьким", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Гантелі до грудей упритул на горизонтальній лавці", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Гантеля за головою", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Бруси вузько", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"}
    ],
    "Передпліччя": [
        {"exercise": "Підйом штанги на біцепс", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Вертикальний жим на стільці", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Горизонтальний жим на стільці", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Горизонтальні провороти", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Підйом-прокрут-опустити", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Скотт/гантеля на передпліччя", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"}
    ],
    "Ікри": [
        {"exercise": "Вузький жим платформи", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Підйоми з гантелями в руках", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"},
        {"exercise": "Тренажер", "link": "https://www.youtube.com/watch?v=KwWKiXJp0SI"}
    ]
}

# Функція для створення меню кнопок
def get_muscle_group_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("💪 Грудні м'язи", callback_data="Грудні м'язи")],
        [InlineKeyboardButton("🔥 Спина", callback_data="Спина")],
        [InlineKeyboardButton("🦵 Ноги", callback_data="Ноги")],
        [InlineKeyboardButton("🏋️‍♂️ Плечі", callback_data="Плечі")],
        [InlineKeyboardButton("🔑 Прес", callback_data="Прес")],
        [InlineKeyboardButton("💥 Біцепс", callback_data="Біцепс")],
        [InlineKeyboardButton("🔥 Трицепс", callback_data="Трицепс")],
        [InlineKeyboardButton("💪 Передпліччя", callback_data="Передпліччя")],
        [InlineKeyboardButton("🦵 Ікри", callback_data="Ікри")]
    ])

# Функція для створення кнопки "Згенерувати тренування"
def get_generate_workout_button(group):
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Згенерувати тренування", callback_data=f"generate_{group}")]
    ])

# Функція для обробки команди /start
async def start(update: Update, context: CallbackContext) -> None:
    user = update.effective_user
    username = user.username if user.username else user.first_name
    await update.message.reply_text(
        f"Привіт, {username}! Раді бачити тебе в нашому фітнес-боті! 🏋️‍♂️\n\n"
        "Цей бот допоможе тобі обрати вправи для тренувань. Щоб почати тренування, використай команду /nexttraining "
        "та обери групу м'язів, яку хочеш прокачати.\n\n"
        "Гайда тренуватися та досягати своїх цілей! 💪\n\n",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("Обчислити ІМТ", callback_data="calculate_bmi")]
        ])
    )


# Функція для обробки команди /nexttraining
async def nexttraining(update: Update, context: CallbackContext) -> None:
    await update.message.reply_text(
        "Наступний день тренувань! Обери групу м'язів для тренування:",
        reply_markup=get_muscle_group_menu()
    )

# Функція для обробки команди /restart
async def restart(update: Update, context: CallbackContext) -> None:
    context.chat_data.clear()
    await update.message.reply_text("Бот перезапущений. Напишіть /start, щоб почати заново.")

# Функція для обробки вибору групи м'язів через кнопки
async def button(update: Update, context: CallbackContext) -> None:
    query = update.callback_query
    data = query.data

    if data.startswith("generate_"):
        group = data.split("_")[1]
        if group in exercises:
            # Визначаємо кількість вправ для кожної групи м'язів
            if group in ["Прес", "Ікри"]:
                num_exercises = 2
            else:
                num_exercises = random.randint(3, 4)

            selected_exercises = random.sample(exercises[group], k=num_exercises)
            workout = ""

            for ex in selected_exercises:
                # Якщо це "Жим штанги лежачи", додаємо кнопку з посиланням
                if isinstance(ex, dict):
                    workout += f"{ex['exercise']} <a href='{ex['link']}'>🎥</a>\n"
                else:
                    workout += f"{ex}\n"

            await query.answer()
            await query.edit_message_text(f"💥 <b>Вправи для {group}:</b>\n{workout}", parse_mode="HTML")
        else:
            await query.answer()
            await query.edit_message_text("❌ Невірна група м'язів. Спробуйте ще раз.")
    elif data == "calculate_bmi":
        await query.answer()
        await query.edit_message_text("Введіть свою вагу (в кг):")
        context.chat_data['state'] = 'waiting_for_weight'
    else:
        group = data
        if group in exercises:
            await query.answer()
            workout_text = f"💥 <b>Вправи для {group}:</b>\n"
            for ex in exercises[group]:
                if isinstance(ex, dict):
                    workout_text += f"{ex['exercise']} <a href='{ex['link']}'>🎥</a>\n"
                else:
                    workout_text += f"{ex}\n"
            await query.edit_message_text(
                workout_text,
                reply_markup=get_generate_workout_button(group),
                parse_mode="HTML"
            )
        else:
            await query.answer()
            await query.edit_message_text("❌ Невірна група м'язів. Спробуйте ще раз.")

# Функція для обробки випадкового тексту
async def handle_text(update: Update, context: CallbackContext) -> None:
    user_input = update.message.text
    state = context.chat_data.get('state')

    if state == 'waiting_for_weight':
        try:
            # Замінюємо кому на крапку
            weight = float(user_input.replace(",", "."))
            context.chat_data['weight'] = weight
            context.chat_data['state'] = 'waiting_for_height'
            await update.message.reply_text("Введіть свій ріст (в см):")
        except ValueError:
            await update.message.reply_text("Невірний формат ваги. Введіть вагу в кг.")
    elif state == 'waiting_for_height':
        try:
            height = float(user_input)
            weight = context.chat_data['weight']
            height_meters = height / 100  # Перетворюємо см в метри
            bmi = weight / (height_meters * height_meters)
            bmi_text = f"Ваш ІМТ: {bmi:.2f}\n"
            if bmi < 18.5:
                bmi_text += "Ви маєте недостатню вагу. Рекомендації:\n"
                bmi_text += "1. Збільште споживання калорій.\n"
                bmi_text += "2. Включіть більше білків та здорових жирів у ваш раціон.\n"
                bmi_text += "3. Регулярно тренуйтесь, включаючи силові тренування.\n"
            elif 18.5 <= bmi < 24.9:
                bmi_text += "Ви маєте нормальну вагу. Рекомендації:\n"
                bmi_text += "1. Підтримуйте збалансований раціон.\n"
                bmi_text += "2. Регулярно тренуйтесь, включаючи кардіо та силові тренування.\n"
                bmi_text += "3. Слідкуйте за рівнем стресу та якістю сну.\n"
            elif 25 <= bmi < 29.9:
                bmi_text += "Ви маєте надмірну вагу. Рекомендації:\n"
                bmi_text += "1. Зменште споживання калорій.\n"
                bmi_text += "2. Включіть більше овочів, фруктів та цільних зерен у ваш раціон.\n"
                bmi_text += "3. Регулярно тренуйтесь, включаючи кардіо та силові тренування.\n"
            else:
                bmi_text += "Ви маєте ожиріння. Рекомендації:\n"
                bmi_text += "1. Зверніться до лікаря для консультації.\n"
                bmi_text += "2. Зменште споживання калорій та збільште фізичну активність.\n"
                bmi_text += "3. Включіть більше овочів, фруктів та цільних зерен у ваш раціон.\n"
            await update.message.reply_text(bmi_text)
            context.chat_data.clear()
        except ValueError:
            await update.message.reply_text("Невірний формат росту. Введіть ріст в см.")
    else:
        await update.message.reply_text(
            "❗ Не бався, краще вводь /nexttraining, обирай групу м'язів та гайда тренуватися! 💪"
        )

def main():
    token = '7913720820:AAGudEwS4rl7PcttwKpl9_5h2QnL2YteTcQ'
    application = Application.builder().token(token).build()

    # Додаємо обробники команд
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('nexttraining', nexttraining))
    application.add_handler(CommandHandler('restart', restart))

    # Додаємо обробник для кнопок
    application.add_handler(CallbackQueryHandler(button))  # Обробка натискання кнопок

    # Додаємо обробник для випадкового тексту
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    # Запускаємо бота
    application.run_polling()

if __name__ == '__main__':
    main()