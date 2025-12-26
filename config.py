# config.py - ملف الإعدادات

APP_CONFIG = {
    "knowledge_file": "knowledge_base.json",
    "conversation_history_file": "conversations/",
    "language": "ar",  # ar للعربية، en للإنجليزية
    "max_history": 100,  # أقصى عدد للأسئلة المخزنة
    "auto_save": True,  # حفظ تلقائي للمحادثات
    "export_formats": ["txt", "json", "csv"]
}

# ألوان للواجهة (اختياري)
COLORS = {
    "question": "\033[94m",  # أزرق
    "answer": "\033[92m",    # أخضر
    "error": "\033[91m",     # أحمر
    "warning": "\033[93m",   # أصفر
    "info": "\033[96m",      # سماوي
    "reset": "\033[0m"      # إعادة الضبط
}