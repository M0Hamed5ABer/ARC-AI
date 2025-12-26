# run.py - للتشغيل السريع

import sys
import os

# إضافة المسار الحالي لـ Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main_app import ArchitectureExpert

def main():
    print("="*60)
    print("🚀 تشغيل خبير العمارة")
    print("="*60)
    
    # اختيار ملف قاعدة المعرفة
    knowledge_files = [f for f in os.listdir('.') if f.endswith('.json')]
    
    if knowledge_files:
        print("📁 ملفات قاعدة المعرفة المتاحة:")
        for i, file in enumerate(knowledge_files, 1):
            print(f"  {i}. {file}")
        
        choice = input("\n🔹 اختر رقم الملف (أدخل للافتراضي): ").strip()
        
        if choice.isdigit() and 1 <= int(choice) <= len(knowledge_files):
            knowledge_file = knowledge_files[int(choice)-1]
        else:
            knowledge_file = "knowledge_base.json"
    else:
        knowledge_file = "knowledge_base.json"
        print(f"📁 استخدام الملف الافتراضي: {knowledge_file}")
    
    # إنشاء الخبير
    expert = ArchitectureExpert(knowledge_file)
    
    # بدء المحادثة
    expert.interactive_chat()
    
    # خيارات إضافية
    print("\n" + "="*60)
    print("🔧 خيارات إضافية:")
    print("  1. حفظ المحادثة")
    print("  2. تصدير قاعدة المعرفة")
    print("  3. إنهاء")
    
    choice = input("\n🔹 اختر خياراً (1-3): ").strip()
    
    if choice == "1":
        result = expert.export_conversation()
        print(result)
    elif choice == "2":
        # يمكنك إضافة وظيفة التصدير هنا
        print("⏳ قريباً...")

if __name__ == "__main__":
    main()