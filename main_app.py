# main_app.py - الملف الرئيسي الذي يستخدم قاعدة المعرفة

import json
import os
from pathlib import Path
from datetime import datetime

class ArchitectureExpert:
    def __init__(self, knowledge_file="knowledge_base.json"):
        """تهيئة الخبير مع ملف قاعدة المعرفة"""
        self.knowledge_file = knowledge_file
        self.knowledge_base = self._load_knowledge_base()
        self.conversation_history = []
    
    def _load_knowledge_base(self):
        """تحميل قاعدة المعرفة من ملف JSON"""
        try:
            if not os.path.exists(self.knowledge_file):
                print(f"⚠️ ملف {self.knowledge_file} غير موجود، جاري إنشاء قاعدة معرفة افتراضية...")
                return self._create_default_knowledge()
            
            with open(self.knowledge_file, 'r', encoding='utf-8') as f:
                knowledge = json.load(f)
            
            print(f"✅ تم تحميل قاعدة المعرفة من {self.knowledge_file}")
            print(f"📊 المحتويات: {len(knowledge)} قسم رئيسي")
            return knowledge
            
        except json.JSONDecodeError as e:
            print(f"❌ خطأ في قراءة ملف JSON: {e}")
            return self._create_default_knowledge()
        except Exception as e:
            print(f"❌ خطأ غير متوقع: {e}")
            return self._create_default_knowledge()
    
    def _create_default_knowledge(self):
        """إنشاء قاعدة معرفة افتراضية إذا لم يوجد ملف"""
        return {
            "doors": {
                "default": {
                    "name": "باب داخلي",
                    "dimensions": "2.1م ارتفاع × 0.9م عرض",
                    "material": "خشب"
                }
            }
        }
    
    def search_knowledge(self, query):
        """بحث في قاعدة المعرفة"""
        query_lower = query.lower()
        results = []
        
        # البحث في الأسئلة الشائعة (Q&A)
        if "qna" in self.knowledge_base:
            for qna_item in self.knowledge_base["qna"]:
                # البحث في السؤال
                if query_lower in qna_item["question"].lower():
                    results.append(f"❓ {qna_item['question']}\n💡 {qna_item['answer']}")
                    continue
                
                # البحث في الكلمات المفتاحية
                if "keywords" in qna_item:
                    for keyword in qna_item["keywords"]:
                        if keyword.lower() in query_lower:
                            results.append(f"❓ {qna_item['question']}\n💡 {qna_item['answer']}")
                            break
        
        # البحث في الأبواب
        if "doors" in self.knowledge_base and any(word in query_lower for word in ["باب", "door"]):
            results.append("\n🚪 الأبواب:")
            for door_id, door_info in self.knowledge_base["doors"].items():
                details = []
                for key, value in door_info.items():
                    if isinstance(value, list):
                        details.append(f"{key}: {', '.join(value)}")
                    else:
                        details.append(f"{key}: {value}")
                
                results.append(f"  • {door_info.get('name', door_id)}: {' | '.join(details)}")
        
        # البحث في النوافذ
        if "windows" in self.knowledge_base and any(word in query_lower for word in ["نافذة", "window"]):
            results.append("\n🪟 النوافذ:")
            for window_id, window_info in self.knowledge_base["windows"].items():
                details = []
                for key, value in window_info.items():
                    if isinstance(value, list):
                        details.append(f"{key}: {', '.join(value)}")
                    else:
                        details.append(f"{key}: {value}")
                
                results.append(f"  • {window_info.get('name', window_id)}: {' | '.join(details)}")
        
        # البحث في الأثاث
        if "furniture" in self.knowledge_base and any(word in query_lower for word in ["طاولة", "كنبة", "سرير", "خزانة", "table", "sofa", "bed", "wardrobe"]):
            results.append("\n🪑 الأثاث:")
            for furniture_id, furniture_info in self.knowledge_base["furniture"].items():
                if "dimensions" in furniture_info:
                    results.append(f"  • {furniture_info.get('name', furniture_id)}: {furniture_info['dimensions']}")
        
        # البحث في المواد
        if "materials" in self.knowledge_base and any(word in query_lower for word in ["خشب", "مادة", "أرضية", "دهان", "wood", "material", "floor", "paint"]):
            results.append("\n📦 المواد:")
            
            if "woods" in self.knowledge_base["materials"]:
                results.append("  • الأخشاب:")
                for wood in self.knowledge_base["materials"]["woods"]:
                    if isinstance(wood, dict):
                        name = wood.get("name", "خشب")
                        uses = wood.get("uses", [])
                        results.append(f"    - {name}: {', '.join(uses[:3])}")
            
            if "flooring" in self.knowledge_base["materials"]:
                results.append("  • الأرضيات:")
                for floor in self.knowledge_base["materials"]["flooring"]:
                    if isinstance(floor, dict):
                        name = floor.get("name", "أرضية")
                        best_for = floor.get("best_for", [])
                        results.append(f"    - {name}: {', '.join(best_for[:3])}")
        
        # البحث في المقاسات القياسية
        if "standard_sizes" in self.knowledge_base and any(word in query_lower for word in ["مقاس", "حجم", "قياسي", "standard", "size"]):
            results.append("\n📏 المقاسات القياسية:")
            
            if "rooms" in self.knowledge_base["standard_sizes"]:
                results.append("  • الغرف:")
                for room, info in self.knowledge_base["standard_sizes"]["rooms"].items():
                    if isinstance(info, dict) and "dimensions" in info:
                        results.append(f"    - {room}: {info['dimensions']}")
        
        # إذا لم توجد نتائج
        if not results:
            results.append("لم أجد معلومات عن سؤالك. 💡 جرب:\n• 'أبعاد الباب'\n• 'مقاسات الغرف'\n• 'أنواع الخشب'")
        
        return results
    
    def ask(self, question):
        """معالجة السؤال"""
        # حفظ السؤال في السجل
        self.conversation_history.append({
            "time": datetime.now().strftime("%H:%M:%S"),
            "question": question,
            "type": "user"
        })
        
        # البحث في قاعدة المعرفة
        results = self.search_knowledge(question)
        
        if results:
            answer = "\n".join(results)
            source = "📚 قاعدة المعرفة"
        else:
            answer = "عذراً، لا أملك معلومات عن هذا السؤال."
            source = "❌ غير متوفر"
        
        # حفظ الإجابة في السجل
        self.conversation_history.append({
            "time": datetime.now().strftime("%H:%M:%S"),
            "answer": answer,
            "source": source
        })
        
        return answer, source
    
    def interactive_chat(self):
        """محادثة تفاعلية"""
        print("\n" + "="*60)
        print("🏗️  خبير العمارة - نظام قاعدة المعرفة الخارجية")
        print("="*60)
        print(f"📁 قاعدة المعرفة: {self.knowledge_file}")
        print("💡 يمكنني الإجابة عن أسئلة العمارة والديكور")
        print("="*60)
        
        while True:
            question = input("\n👤 سؤالك (أو 'خروج'): ").strip()
            
            if question.lower() in ["خروج", "exit", "quit"]:
                print("👋 مع السلامة!")
                break
            
            if question.lower() in ["مساعدة", "help"]:
                print("\n💡 أمثلة للأسئلة:")
                print("• ما هي أبعاد الباب الداخلي؟")
                print("• ما هي أفضل أرضية للمطبخ؟")
                print("• كم تبلغ مساحة غرفة النوم القياسية؟")
                print("• What are standard door dimensions?")
                continue
            
            print("🤖 جاري البحث...", end="", flush=True)
            answer, source = self.ask(question)
            print(f"\r🤖 [{source}]")
            print(answer)
    
    def export_conversation(self, filename=None):
        """تصدير سجل المحادثة"""
        if not filename:
            filename = f"conversation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("سجل محادثة خبير العمارة\n")
                f.write("="*50 + "\n\n")
                
                for entry in self.conversation_history:
                    if "question" in entry:
                        f.write(f"👤 ({entry['time']}): {entry['question']}\n")
                    elif "answer" in entry:
                        f.write(f"🤖 [{entry['source']}]: {entry['answer']}\n\n")
            
            return f"✅ تم حفظ المحادثة في: {filename}"
        except Exception as e:
            return f"❌ خطأ في الحفظ: {e}"

# تشغيل التطبيق
if __name__ == "__main__":
    # إنشاء الخبير مع ملف قاعدة المعرفة
    expert = ArchitectureExpert("knowledge_base.json")
    
    # بدء المحادثة
    expert.interactive_chat()
    
    # عرض خيار الحفظ
    if expert.conversation_history:
        print("\n" + "="*60)
        save_option = input("🔹 هل تريد حفظ سجل المحادثة؟ (نعم/لا): ")
        
        if save_option.lower() in ["نعم", "yes", "y"]:
            result = expert.export_conversation()
            print(result)
    
    print("\n🎉 شكراً لاستخدامك خبير العمارة!")