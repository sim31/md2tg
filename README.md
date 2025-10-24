# Markdown to Telegram converter bot

Copy pasting markdown into telegram chats do not work (it is not rendered correctly), even if using their own [Telegram V2 format](https://core.telegram.org/bots/api#markdownv2-style).

This is a simple script that converts markdown to Telegram MarkdownV2 style and sends it to a Telegram chat using Telegram Bot API. Then you can simply copy the message from bot and paste it into intended telegram chat.

## Usage
Setup environment:
```bash
virtualenv venv
source venv/bin/activate
pip install -r requirements.txt
```

Run the script specifying markdown file to convert:
```bash
python main.py <markdown_file>
```

You can also provide markdown from stdin:
```bash
python main.py
<...paste your markdown here...>
CTRL+D
```

Deactivate environment:
```bash
deactivate
```
