import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from config.settings import settings

# Setup logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

class TelegramBot:
    """Main Telegram Bot Class"""
    
    def __init__(self):
        self.token = settings.TELEGRAM_BOT_TOKEN
        self.app = Application.builder().token(self.token).build()
        self.register_handlers()
    
    def register_handlers(self):
        """Register all command handlers"""
        self.app.add_handler(CommandHandler("start", self.start))
        self.app.add_handler(CommandHandler("help", self.help))
        self.app.add_handler(CommandHandler("about", self.about))
        self.app.add_error_handler(self.error_handler)
    
    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /start command"""
        user = update.effective_user
        logger.info(f"User {user.id} ({user.username}) started the bot")
        
        welcome_text = f"""
🎉 *Hello {user.first_name}!*

Welcome to your first DevOps Telegram Bot!

I can help you with:
• Learning DevOps concepts
• Getting system information
• Testing deployments

Type /help to see all commands!
        """
        await update.message.reply_text(welcome_text, parse_mode='Markdown')
    
    async def help(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /help command"""
        help_text = """
📚 *Available Commands:*

/start - Start the bot
/help - Show this help message
/about - About this bot

*Pro Tip:* This bot is running in a Docker container!
        """
        await update.message.reply_text(help_text, parse_mode='Markdown')
    
    async def about(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /about command"""
        about_text = """
🤖 *About This Bot*

• *Version:* 1.0.0
• *Language:* Python
• *Framework:* python-telegram-bot
• *Deployment:* Docker
• *Author:* A DevOps Student

Built with ❤️ for learning DevOps!
        """
        await update.message.reply_text(about_text, parse_mode='Markdown')
    
    async def error_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle errors"""
        logger.error(f"Error occurred: {context.error}")
        if update and update.effective_message:
            await update.effective_message.reply_text(
                "❌ Something went wrong! Please try again."
            )
    
    def run(self):
        """Start the bot"""
        logger.info("Starting Telegram Bot...")
        self.app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    bot = TelegramBot()
    bot.run()