import os
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

class Settings:
    """Application settings"""
    
    # Bot Configuration
    TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
    ENVIRONMENT = os.getenv('ENVIRONMENT', 'development')
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    # Validate required settings
    if not TELEGRAM_BOT_TOKEN:
        raise ValueError("TELEGRAM_BOT_TOKEN is required in .env file")
    
    # Logging Configuration
    LOGGING_CONFIG = {
        'version': 1,
        'disable_existing_loggers': False,
        'formatters': {
            'standard': {
                'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            },
        },
        'handlers': {
            'console': {
                'class': 'logging.StreamHandler',
                'formatter': 'standard',
                'level': LOG_LEVEL,
            },
            'file': {
                'class': 'logging.FileHandler',
                'filename': 'logs/bot.log',
                'formatter': 'standard',
                'level': LOG_LEVEL,
            },
        },
        'loggers': {
            '': {
                'handlers': ['console', 'file'],
                'level': LOG_LEVEL,
                'propagate': True
            },
        }
    }

# Create settings instance
settings = Settings()