# Echosend

Wrote this small Python script so I could send files to my Telegram chat straight from the terminal.


## Setup

Clone the repo into `~/Echosend` and install `requests`.

```bash
python3 -m pip install requests
```

Set your Telegram bot token and the ID of the chat where you want the files to go.

```bash
export TG_TOKEN="your-bot-token"
export TG_CHAT_ID="your-chat-id"
```

To use `echosend` command from any folder, add this line to `~/.bashrc`.

```bash
alias echosend='python3 "$HOME/Echosend/send.py"'
```

Reload the bash with `source ~/.bashrc`. Put the two `export` lines to `~/.bashrc` so you run the command on new terminals too.

## Usage

Send one file or list several in the same command.

```bash
echosend report.pdf
echosend loop.py assignment2.py
```