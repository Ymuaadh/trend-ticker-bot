# trend-ticker-bot

trend-ticker-bot

A bot that watches what's trending on social media and checks whether a token with that name exists on DexScreener.

Memecoins tend to launch within hours of a keyword going viral. Spotting one means keeping X and TikTok open in one tab and DexScreener in another, then cross-checking by hand. This project is my attempt to automate that loop, and to make it usable by people who have never traded before.

Status

Early development. I'm a final-year student and fairly new to coding, so I'm building this one piece at a time.

What works right now:

Searching DexScreener for tokens that match a keyword
Filtering results by minimum liquidity, FDV and market cap

What doesn't exist yet:

Pulling trending keywords from X and TikTok (the list in bot.py is hardcoded for now)
Alerts (Telegram, email, push notifications)
Anything that touches a wallet
How it's meant to work
Grab trending keywords from X and TikTok
Search DexScreener for tokens matching each keyword
Drop anything under the liquidity, FDV or market cap limits you set
Send you an alert with what's left

Auto buy/sell at a target market cap is planned, but it will be optional and off by default. A bot that spends money on its own needs a lot more testing than I've done so far.
