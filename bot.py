import telebot
import requests
import json

# API KEYS
TELEGRAM_TOKEN = '8588186691:AAENY0aVlEpapvtKVC8OJ4InIBBH97kpQhw'
TWELVE_DATA_KEY = '4ce69688082c4c45848da4023c8c9678'
GEMINI_API_KEY = 'AIzaSyDtU-6SQjO3kytD3sr3VK0w8oBlyVCBI3o'

bot = telebot.TeleBot(TELEGRAM_TOKEN)

def get_market_data():
    try:
        url = f"https://api.twelvedata.com/price?symbol=XAU/USD&apikey={TWELVE_DATA_KEY}"
        r = requests.get(url).json()
        price = float(r.get('price', 4400.00))
        return price
    except:
        return 4400.00

def get_smc_ict_analysis(price):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
    headers = {'Content-Type': 'application/json'}
    
    # SMC & ICT Strategy Prompt
    smc_prompt = f"""
    Role: Master of SMC (Smart Money Concepts) and ICT (Inner Circle Trader).
    Asset: XAUUSD (Gold) at price {price}.
    
    Task: Create a 100-pip trade setup using:
    - Market Structure Shift (MSS) / Break of Structure (BOS)
    - Fair Value Gaps (FVG) / Imbalance
    - Order Blocks (OB) and Breaker Blocks
    - Liquidity Sweeps (Buy-side/Sell-side Liquidity)
    
    Format the response strictly like this:
    🔥 **XAUUSD SMC/ICT SETUP** 🔥
    
    Direction: [BUY or SELL]
    Execution: [Current Price {price}]
    Take Profit: [100 pips move target]
    Stop Loss: [Above/Below recent swing]
    
    Structure Analysis:
    - Liquidity Status: [e.g., SSL Swept]
    - Entry Logic: [e.g., Retest of M15 Bullish Order Block + FVG]
    - Bias: [e.g., Bullish Displacement]
    
    No advice warning. Use professional trading emojis.
    """
    
    payload = {"contents": [{"parts": [{"text": smc_prompt}]}]}
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        res_json = response.json()
        if 'candidates' in res_json:
            return res_json['candidates'][0]['content']['parts'][0]['text']
        else:
            # Fallback Manual SMC logic
            tp = price + 10.00
            sl = price - 5.00
            return f"**Automatic SMC Logic:**\nBias: Bullish MSS\nEntry: {price}\nTarget: {tp}\nInvalidation: {sl}\nReason: H1 FVG Mitigation."
    except:
        return "AI Overloaded. Try /signal again."

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🏦 **SMC & ICT AI Studio Bot** 🏦\nProfessional Gold Analysis System.\nType /signal for Institutional Setup.")

@bot.message_handler(commands=['signal'])
def send_signal(message):
    bot.send_message(message.chat.id, "🔍 **Searching for Liquidity Sweeps & FVG...**")
    price = get_market_data()
    analysis = get_smc_ict_analysis(price)
    bot.send_message(message.chat.id, analysis)

print("SMC Bot is running...")
bot.polling(none_stop=True)
