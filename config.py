# config.py — all tuneable values in one place
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN: str        = os.environ["BOT_TOKEN"]
CLAUDE_API_KEY: str   = os.environ["CLAUDE_API_KEY"]

# Your Telegram username (without @) and numeric user ID
ADMIN_USERNAME: str   = "krutoichel224"
ADMIN_ID: int         = int(os.getenv("ADMIN_ID", "0"))   # run /getid after first launch

# Your bot's Telegram @username — shown in TikTok requirements text
BOT_USERNAME: str     = os.getenv("BOT_USERNAME", "YourBotUsername")

# Free tier
FREE_DAILY_SECONDS: int = 1800          # 30 min per day
FREE_DAILY_BOTS: int    = 5             # max bot generations per day on free

# Premium pricing
PREMIUM_STARS_MONTHLY: int = 500        # ~$6.50 at current Star rate
PREMIUM_STARS_3MONTH: int  = 1200       # ~$15.60 — slight discount

# AI
CLAUDE_MODEL: str     = "claude-sonnet-4-6"
FREE_MAX_TOKENS: int  = 2500
PREMIUM_MAX_TOKENS: int = 4500

# TikTok promo — view thresholds and corresponding days of premium
# Ordered highest-first so the first match wins
TIKTOK_TIERS: list[tuple[int, int, str]] = [
    (20_000, 30, "1 Month"),
    (15_000, 25, "25 Days"),
    (10_000, 14, "14 Days"),
    ( 5_000,  3, "3 Days"),
    ( 3_000,  1, "1 Day"),
]
