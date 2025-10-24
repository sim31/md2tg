import os
import sys
from dotenv import load_dotenv
from telebot import TeleBot

import telegramify_markdown

customize = telegramify_markdown.customize.get_runtime_config() # Get the global Customize singleton instance
customize.markdown_symbol.head_level_1 = "⭐"

# Read filepath from commandline argument and read the file. If no command line argument is given, read multiline input from stdin.
if len(sys.argv) > 1:
    filepath = sys.argv[1]
    with open(filepath, 'r') as f:
        md = f.read()
else:
    print("Enter markdown, ctrl+d to stop:\n")

    md = sys.stdin.read()

# print("original: ", md)

# export Markdown to Telegram MarkdownV2 style.
converted = telegramify_markdown.markdownify(
    md,
    max_line_length=None,  # If you want to change the max line length for links, images, set it to the desired value.
)
print("-----------------------------------")
print("---------Converted----------------")
print("-----------------------------------")
print("")
print(converted)


# Send to telegram
load_dotenv()
telegram_bot_token = os.getenv("TELEGRAM_BOT_TOKEN", None)
chat_id = os.getenv("TELEGRAM_CHAT_ID", None)
bot = TeleBot(telegram_bot_token)
bot.send_message(
    chat_id,
    converted,
    parse_mode="MarkdownV2" # IMPORTANT: Must be sent with "MarkdownV2" parse mode
)