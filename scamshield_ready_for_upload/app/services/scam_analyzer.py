import re

def analyze_message(text: str) -> dict:
    """
    Simulates an AI analyzing a message for scams.
    Returns a dictionary with score, level, flags, explanation, and tips.
    """
    text_lower = text.lower()
    
    # Define Red Flags
    red_flags = {
        "shoshilinch": ["tezroq", "darhol", "shoshilinch", "vaqt tugayapti", "urgent", "hurry", "zudlik bilan"],
        "pul_talab_qilish": ["karta raqami", "to'lov", "payme", "click", "pul o'tkazish", "uzcard", "humo", "cvv"],
        "shaxsiy_malumotlar": ["parol", "kodni ayting", "sms kod", "tasdiqlash kodi", "pin", "pasport"],
        "yolg'on_vada": ["yutuq", "lotereya", "tabriklaymiz", "sovg'a", "yutib oldingiz", "bepul", "aksiyada g'olib"],
        "shubhali_havola": ["http://", "bit.ly", "t.me/", ".ru/", ".xyz", ".top", ".site"]
    }
    
    found_flags = []
    score = 0
    
    # Check for flags
    for category, words in red_flags.items():
        for word in words:
            if word in text_lower:
                if category == "shoshilinch":
                    score += 15
                    found_flags.append(f"⏱ Shoshiltiruvchi so'zlar: '{word}'")
                elif category == "pul_talab_qilish":
                    score += 30
                    found_flags.append(f"💸 Pul/karta so'rash: '{word}'")
                elif category == "shaxsiy_malumotlar":
                    score += 40
                    found_flags.append(f"🔐 Shaxsiy/maxfiy ma'lumot so'rash: '{word}'")
                elif category == "yolg'on_vada":
                    score += 25
                    found_flags.append(f"🎁 Yolg'on va'da/Yutuq: '{word}'")
                elif category == "shubhali_havola":
                    score += 20
                    found_flags.append(f"🔗 Shubhali havola (ssilka): '{word}'")
                # Break to avoid adding multiple words from the same category
                break

    # If message is extremely short and has no context, it's just unknown.
    if len(text) < 10 and score == 0:
        return {
            "score": 0,
            "level": "Noma'lum",
            "flags": [],
            "explanation": "Xabar juda qisqa, tahlil qilish uchun yetarli ma'lumot yo'q.",
            "tips": "Iltimos, to'liq xabarni yuboring."
        }

    # Normalize score
    score = min(score, 100)
    
    # Determine Threat Level
    if score >= 70:
        level = "🔴 XAVFLI (Dangerous)"
        explanation = "Bu xabar juda shubhali va firibgarlik (Scam) ehtimoli juda yuqori. Xabarda bir nechta qizil bayroqlar (red flags) mavjud."
        tips = "Hech qanday ssilka ustiga bosmang! Parol, SMS kod yoki karta raqamingizni bermang!"
    elif score >= 40:
        level = "🟡 SHUBHALI (Suspicious)"
        explanation = "Bu xabarda shubhali elementlar bor. U ijtimoiy injeneriya yoki reklamaga o'xshaydi."
        tips = "Jo'natuvchini taniydigan bo'lsangiz ham, ma'lumotlarni tasdiqlashdan oldin ehtiyot bo'ling."
    else:
        level = "🟢 XAVFSIZ (Safe)"
        explanation = "Bu xabarda firibgarlik belgilari topilmadi."
        tips = "Garchi xavfsiz ko'rinsada, internetda doim ehtiyotkor bo'ling."
        
    return {
        "score": score,
        "level": level,
        "flags": found_flags,
        "explanation": explanation,
        "tips": tips
    }

def get_gauge(score: int) -> str:
    """Returns a visual representation of the score."""
    filled = int((score / 100) * 10)
    empty = 10 - filled
    return f"[{'█' * filled}{'░' * empty}] {score}%"
