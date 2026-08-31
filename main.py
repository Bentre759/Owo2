import discord
from discord.ext import commands

# Cấu hình quyền hạn cho Bot
intents = discord.Intents.default()
intents.message_content = True

# Đặt tiền tố lệnh là dấu '!'
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'🤖 Bot {bot.user} đã Online sẵn sàng 24/7!')

# Lệnh kiểm tra bot đơn giản
@bot.command()
async def ping(ctx):
    await ctx.send('Pong! 🏓 Bot Python gõ từ Acode và treo trên Render đang chạy siêu ngon!')

# Dán Token Bot Discord của bro vào giữa 2 dấu ngoặc đơn bên dưới
bot.run('THAY_TOKEN_BOT_VÀO_ĐÂY')
