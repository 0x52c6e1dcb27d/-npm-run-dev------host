#!/usr/bin/env python3
"""
بوت توليد أرقام Telegram - الملف الرئيسي
"""

import asyncio
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from bots.generator.bot import GeneratorBot
from bots.generator.config import Config
from shared.logger import setup_logger

async def main():
    """الدالة الرئيسية للتشغيل"""
    # إعداد السجلات
    logger = setup_logger('generator')
    
    print("""
    ╔══════════════════════════════════════╗
    ║      📱 GENERATOR BOT ACTIVATED     ║
    ╚══════════════════════════════════════╝
    """)
    
    # التحقق من الإعدادات
    if not Config.API_ID or not Config.API_HASH:
        logger.error("❌ API_ID أو API_HASH غير موجود!")
        print("يرجى تعيين API_ID و API_HASH في ملف .env")
        return
    
    # إنشاء وتشغيل البوت
    bot = GeneratorBot(
        api_id=Config.API_ID,
        api_hash=Config.API_HASH,
        session_name=Config.SESSION_NAME
    )
    
    try:
        await bot.start()
        logger.info("✅ بوت التوليد يعمل الآن!")
        
        # تشغيل حتى الإيقاف
        await bot.run_until_disconnected()
        
    except KeyboardInterrupt:
        logger.info("⏹️  تم إيقاف البوت بواسطة المستخدم")
    except Exception as e:
        logger.error(f"❌ خطأ غير متوقع: {e}")
    finally:
        logger.info("🔄 تنظيف الموارد...")

if __name__ == '__main__':
    asyncio.run(main())