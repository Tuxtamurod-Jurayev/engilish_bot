# Kinobot Pronunciation Bot

Bu loyiha ingliz tilidagi matnni qabul qilib, uning talaffuzini `mp3` audio shaklida qaytaruvchi Telegram botning MVP versiyasidir.

## Imkoniyatlar

- Inglizcha so'z va gaplarni qabul qiladi
- Matnni tozalaydi va tekshiradi
- `American English` va `British English` talaffuzini qo'llab-quvvatlaydi
- Audio natijani Telegram ichida yuboradi

## Tuzilma

- `bot.py` - asosiy ishga tushirish fayli
- `handlers/` - Telegram xabarlarini qayta ishlash
- `services/tts.py` - TTS audio generatsiyasi
- `utils/` - matnni tozalash va validatsiya qilish
- `config.py` - `.env` konfiguratsiyasi

## O'rnatish

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

`.env.example` faylidan nusxa olib, `.env` yarating:

```env
BOT_TOKEN=your_telegram_bot_token
DEFAULT_ACCENT=us
```

## Ishga tushirish

```bash
python bot.py
```

## Buyruqlar

- `/start` - bot haqida qisqa ko'rsatma
- `/help` - yordam
- `/accent us` - American English
- `/accent uk` - British English

## Eslatma

`gTTS` audio generatsiyasi uchun tashqi xizmatdan foydalanadi, shuning uchun bot ishlayotgan serverda internet bo'lishi kerak.
