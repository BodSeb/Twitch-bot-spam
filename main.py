import os
import asyncio
import random
import string
from twitchio.ext import commands
from dotenv import load_dotenv

# Загрузка переменных из Secret.env
load_dotenv('Secret.env')

# Инициализация бота с префиксом '%'
bot = commands.Bot(
    token=os.environ['TMI_TOKEN'],
    prefix='%',
    initial_channels=[os.environ['CHANNEL']]
)

# Глобальный флаг и task для спама
spamming_task = None

# Когда бот готов
@bot.event()
async def event_ready():
    print("Бот онлайн!")
    channel = bot.connected_channels[0]
    await channel.send("/me подключился!")

# Обработка сообщений в чате
@bot.event()
async def event_message(message):
    if message.echo:  # Игнорируем свои сообщения
        return
    await bot.handle_commands(message)

# Команда %возня — старт спама
@bot.command(name='возня')
async def start_spam(ctx):
    global spamming_task
    if spamming_task is None or spamming_task.done():
        await ctx.send("Пошло говно по трубам!")
        spamming_task = asyncio.create_task(spam_loop(ctx.channel))
    else:
        await ctx.send("Спам уже идёт!")

async def spam_loop(channel):
    while True:
        length = random.randint(10, 20)
        random_message = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
        await channel.send(random_message)
        await asyncio.sleep(3)

# Команда %stop — стоп спама
@bot.command(name='stop')
async def stop_spam(ctx):
    global spamming_task
    if spamming_task and not spamming_task.done():
        spamming_task.cancel()
        await ctx.send("Я всё ,заебался")
    else:
        await ctx.send("Я не начал")

# Запуск бота
if __name__ == "__main__":
    bot.run()