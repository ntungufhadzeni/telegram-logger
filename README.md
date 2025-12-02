# Telegram Logger

A lightweight custom sink for the [Loguru](https://github.com/Delgan/loguru) library that sends critical log messages directly to a Telegram chat.

## Features

- Integrates seamlessly with Loguru.
- Filters logs by specific levels (default: `ERROR` and `CRITICAL`).
- Supports an optional project name prefix to distinguish logs from multiple services.
- Simple setup with a helper function.

## Prerequisites

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) package manager

## Installation

You can install this package directly from GitHub using `pip`:

```bash
pip install git+https://github.com/ntungufhadzeni/telegram-logger.git
```

Alternatively, if you are using `uv`:
```bash
uv add git+https://github.com/ntungufhadzeni/telegram-logger.git
```


## Usage

### Basic Setup

The easiest way to use the logger is via the `setup_telegram_logger` helper function.

```python
from loguru import logger
from telegram_logger.handler import setup_telegram_logger

# Initialize the Telegram sink
setup_telegram_logger(bot_token="12§3456789:ABCDEFGHIJKLMNOPQRSTUVWXYZ", chat_id=123456789, project_name="PaymentService")
# Now, just log as usual
logger.info("This stays in console/file")
logger.error("This error is sent to Telegram!")
# Output in Telegram: [PaymentService] [ERROR] This error is sent to Telegram!
```