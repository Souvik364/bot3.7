from aiogram import Router, F
from aiogram.types import Message
from config import config

router = Router()

# Simple keyword auto-reply map
# This could be moved to DB/JSON if dynamic management is needed
AUTO_REPLIES = {
    "price": "Please use /start or click Subscribe to see our plans.",
    "cost": "Please use /start or click Subscribe to see our plans.",
    "plan": "We offer 1M, 3M, and 6M plans. Check the menu!",
    "help": "Click 'Support' in the main menu to contact admin.",
    "scam": "We are a legitimate service. Check our reviews channel.",
    "free": "New users get 1 month free trial automatically!",
}

@router.message(F.text)
async def keyword_reply(message: Message):
    text = message.text.lower()
    
    # Check for keywords
    for keyword, reply in AUTO_REPLIES.items():
        if keyword in text:
            await message.reply(reply)
            return
            
    # Basic Anti-Spam / Content Filter (Example)
    BAD_WORDS = ["spam", "buy crypto", "lottery"]
    for bad in BAD_WORDS:
        if bad in text:
            try:
                await message.delete()
                await message.answer("Message deleted: Prohibited content.")
            except:
                pass
            return
