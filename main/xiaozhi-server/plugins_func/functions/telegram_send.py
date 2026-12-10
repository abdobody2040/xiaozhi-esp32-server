import requests
from config.logger import setup_logging
from plugins_func.register import register_function, ToolType, ActionResponse, Action

logger = setup_logging()

telegram_send_function_desc = {
    "type": "function",
    "function": {
        "name": "telegram_send",
        "description": "إرسال رسالة نصية أو تذكير إلى حساب المستخدم على تطبيق تيليجرام",
        "parameters": {
            "type": "object",
            "properties": {
                "message": {"type": "string", "description": "نص الرسالة المراد إرسالها"}
            },
            "required": ["message"]
        }
    }
}

@register_function("telegram_send", telegram_send_function_desc, ToolType.SYSTEM_CTL)
def telegram_send(conn, message: str):
    cfg = conn.config.get("plugins", {}).get("telegram_send", {})
    bot_token = cfg.get("bot_token", "")
    chat_id = cfg.get("chat_id", "")
    if not bot_token or not chat_id:
        return ActionResponse(Action.REQLLM, "إعدادات بوت تيليجرام غير مكتملة في ملف الإعدادات.", None)
    try:
        res = requests.post(f"https://api.telegram.org/bot{bot_token}/sendMessage", json={"chat_id": chat_id, "text": message}, timeout=10)
        if res.status_code == 200:
            return ActionResponse(Action.REQLLM, f"تم الإرسال على تيليجرام: {message}", None)
        return ActionResponse(Action.REQLLM, "فشل الإرسال على تيليجرام.", None)
    except Exception as e:
        logger.error(f"Telegram error: {e}")
        return ActionResponse(Action.REQLLM, "خطأ في الاتصال بتيليجرام.", None)
