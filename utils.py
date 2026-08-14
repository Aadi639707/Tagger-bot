import html
import random

PREMIUM_EMOJIS = [
    '<tg-emoji emoji-id="5461117441612462242">🙂</tg-emoji>', '<tg-emoji emoji-id="6089316228956952135">🔥</tg-emoji>',
    '<tg-emoji emoji-id="6089090515540644835">👑</tg-emoji>', '<tg-emoji emoji-id="5456140674028019486">⚡️</tg-emoji>',
    '<tg-emoji emoji-id="6089255747227489442">😍</tg-emoji>', '<tg-emoji emoji-id="6089049047631403215">❤️</tg-emoji>',
    '<tg-emoji emoji-id="6089051044791194782">🌟</tg-emoji>', '<tg-emoji emoji-id="5395444514028529554">🫦</tg-emoji>',
    '<tg-emoji emoji-id="5269531045165816230">🤡</tg-emoji>', '<tg-emoji emoji-id="6086747400427280859">🥲</tg-emoji>'
]

NORMAL_EMOJIS = ["😀", "❤️", "🔥", "👍", "🥰", "😎", "🌟", "🎉", "👀", "✨"]

def apply_font(text):
    font_map = {
        'a': 'ᴀ', 'b': 'ʙ', 'c': 'ᴄ', 'd': 'ᴅ', 'e': 'ᴇ', 'f': 'ꜰ', 'g': 'ɢ', 'h': 'ʜ', 'i': 'ɪ', 'j': 'ᴊ', 'k': 'ᴋ', 'l': 'ʟ', 'm': 'ᴍ',
        'n': 'ɴ', 'o': 'ᴏ', 'p': 'ᴘ', 'q': 'ǫ', 'r': 'ʀ', 's': 'ꜱ', 't': 'ᴛ', 'u': 'ᴜ', 'v': 'ᴠ', 'w': 'ᴡ', 'x': 'x', 'y': 'ʏ', 'z': 'ᴢ',
        'A': 'ᴀ', 'B': 'ʙ', 'C': 'ᴄ', 'D': 'ᴅ', 'E': 'ᴇ', 'F': 'ꜰ', 'G': 'ɢ', 'H': 'ʜ', 'I': 'ɪ', 'J': 'ᴊ', 'K': 'ᴋ', 'L': 'ʟ', 'M': 'ᴍ',
        'N': 'ɴ', 'O': 'ᴏ', 'P': 'ᴘ', 'Q': 'ǫ', 'R': 'ʀ', 'S': 'ꜱ', 'T': 'ᴛ', 'U': 'ᴜ', 'V': 'ᴠ', 'W': 'ᴡ', 'X': 'x', 'Y': 'ʏ', 'Z': 'ᴢ'
    }
    return "".join(font_map.get(c, c) for c in text)
  
