import asyncio
asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

import discord
from discord.ext import commands, tasks
from discord import app_commands
from datetime import datetime
import os
from dotenv import load_dotenv
import logging

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bot.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

intents = discord.Intents.default()
intents.messages = True
intents.message_content = True
intents.members = True
intents.reactions = True

class MyBot(commands.Bot):
    def __init__(self):
        super().__init__(
            command_prefix=".",
            intents=intents,
            case_insensitive=True,
            help_command=None
        )

    async def setup_hook(self):
        await self.tree.sync()
        logger.info('Comandos slash sincronizados!')

bot = MyBot()

@bot.event
async def on_ready():
    logger.info(f'Bot conectado como {bot.user.name} (ID: {bot.user.id})')
    logger.info(f'Conectado a {len(bot.guilds)} servidores!')

    for guild in bot.guilds:
        try:
            await bot.tree.sync(guild=guild)
            logger.info(f'Comandos sincronizados para {guild.name}')
        except Exception as e:
            logger.error(f'Erro ao sincronizar comandos para {guild.name}: {e}')

    if not enviar_mensagem.is_running():
        enviar_mensagem.start()

    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name="o servidor"
        )
    )

@bot.event
async def on_member_join(member: discord.Member):
    canal = bot.get_channel(1483946469462642811)
    if canal:
        try:
            with open("img/bemvindo.jpg", "rb") as f:
                await canal.send(
                    content=f"🎉 {member.mention} entrou no servidor! Seja bem-vindo!",
                    file=discord.File(f, filename="bemvindo.jpg")
                )
            logger.info(f"Mensagem de boas-vindas enviada para {member.name}")
        except Exception as e:
            logger.error(f"Erro ao enviar imagem de boas-vindas: {e}")

@bot.command(name='ola')
async def ola(ctx: commands.Context, *, texto: str):
    await ctx.send(f"Olá! Você disse: {texto}")

@bot.command(name='falar')
async def falar(ctx: commands.Context, *, texto: str):
    if ctx.author.guild_permissions.administrator:
        await ctx.send(texto)
    else:
        await ctx.send("Você não tem permissão para usar este comando.")

@tasks.loop(minutes=60)
async def enviar_mensagem():
    canal = bot.get_channel(1483946469462642811)
    if not canal:
        logger.warning("Canal de destino não encontrado.")
        return

    hora = datetime.now().hour
    if 0 <= hora < 12:
        saudacao = "Bom dia! ☀️"
        arquivo = "img/bomdia.jpg"
    elif 12 <= hora < 18:
        saudacao = "Boa tarde! 🌤️"
        arquivo = "img/boatarde.jpg"
    else:
        saudacao = "Boa noite! 🌙"
        arquivo = "img/boanoite.jpg"

    try:
        with open(arquivo, 'rb') as f:
            await canal.send(content=saudacao, file=discord.File(f, filename=os.path.basename(arquivo)))
        logger.info(f"Mensagem '{saudacao}' enviada com sucesso.")
    except Exception as e:
        logger.error(f"Erro ao enviar mensagem automática: {e}")

@bot.tree.command(name='ola', description='Diga olá ao bot')
async def ola_slash(interaction: discord.Interaction):
    await interaction.response.send_message(f"Olá, {interaction.user.mention}! Como posso ajudar?")

@bot.tree.command(name='falar', description='Faz o bot enviar uma mensagem')
@app_commands.describe(texto='O texto que o bot deve enviar')
async def falar_slash(interaction: discord.Interaction, texto: str):
    if interaction.user.guild_permissions.administrator:
        await interaction.response.send_message(texto)
    else:
        await interaction.response.send_message(
            "Você não tem permissão para usar este comando.",
            ephemeral=True
        )

@bot.tree.command(name='somar', description='Soma dois números')
@app_commands.describe(num1='Primeiro número', num2='Segundo número')
async def somar(interaction: discord.Interaction, num1: int, num2: int):
    resultado = num1 + num2
    embed = discord.Embed(
        title="Resultado da Soma",
        description=f"{num1} + {num2} = {resultado}",
        color=discord.Color.green()
    )
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name='bomdia', description='Envia uma imagem de bom dia')
async def bom_dia(interaction: discord.Interaction):
    try:
        with open("img/bomdia1.jpg", "rb") as f:
            await interaction.response.send_message(file=discord.File(f, filename="bomdia.jpg"))
    except Exception as e:
        logger.error(f"Erro ao enviar bom dia: {e}")
        await interaction.response.send_message("Erro ao enviar imagem.", ephemeral=True)

@bot.tree.command(name='boatarde', description='Envia uma imagem de boa tarde')
async def boa_tarde(interaction: discord.Interaction):
    try:
        with open("img/boatarde1.jpg", "rb") as f:
            await interaction.response.send_message(file=discord.File(f, filename="boatarde.jpg"))
    except Exception as e:
        logger.error(f"Erro ao enviar boa tarde: {e}")
        await interaction.response.send_message("Erro ao enviar imagem.", ephemeral=True)

@bot.tree.command(name='boanoite', description='Envia uma imagem de boa noite')
async def boa_noite(interaction: discord.Interaction):
    try:
        with open("img/boanoite1.jpg", "rb") as f:
            await interaction.response.send_message(file=discord.File(f, filename="boanoite.jpg"))
    except Exception as e:
        logger.error(f"Erro ao enviar boa noite: {e}")
        await interaction.response.send_message("Erro ao enviar imagem.", ephemeral=True)

@bot.tree.command(name='sexo', description='Envia uma imagem de sexo')
async def sexo(interaction: discord.Interaction):
    try:
        await interaction.response.defer()
        with open("img/sexo.jpg", "rb") as f:
            await interaction.followup.send(file=discord.File(f, filename="sexo.jpg"))
    except Exception as e:
        logger.error(f"Erro ao enviar sexo: {e}")
        try:
            await interaction.followup.send("Erro ao enviar imagem.", ephemeral=True)
        except:
            pass

if __name__ == '__main__':
    if TOKEN:
        try:
            bot.run(TOKEN)
        except discord.LoginFailure:
            logger.error("Token inválido.")
        except Exception as e:
            logger.error(f"Erro ao iniciar o bot: {e}")
    else:
        logger.error("Token não encontrado.")