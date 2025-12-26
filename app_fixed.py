# app_fixed.py - نسخة مصححة تعمل مباشرة

from flask import Flask, render_template, request, jsonify, send_from_directory
import json
import os
from datetime import datetime

app = Flask(__name__, 
           static_folder='static',
           static_url_path='/static',
           template_folder='templates')

app.secret_key = 'architecture-expert-2024'

# تأكد من وجود المجلدات
os.makedirs('static/css', exist_ok=True)
os.makedirs('templates', exist_ok=True)

# تحميل قاعدة المعرفة
def load_knowledge():
    try:
        with open('knowledge_base.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"⚠️ خطأ في تحميل قاعدة المعرفة: {e}")
        # قاعدة معرفة افتراضية
        return {
            "doors": {
                "interior_door": {
                    "name": "الباب الداخلي",
                    "dimensions": "2.1م ارتفاع × 0.9م عرض × 3.5سم سماكة",
                    "material": "خشب صنوبر أو MDF"
                }
            },
            "qna": [
                {
                    "question": "ما هي الأبعاد القياسية للباب الداخلي؟",
                    "answer": "الأبعاد القياسية للباب الداخلي: 2.1م ارتفاع × 0.9م عرض × 3.5سم سماكة",
                    "category": "أبواب"
                }
            ]
        }

knowledge_base = load_knowledge()
print(f"✅ تم تحميل قاعدة المعرفة: {len(knowledge_base.get('qna', []))} سؤال")

# ==================== مسارات الصفحات ====================

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat')
def chat():
    return render_template('chat.html')

@app.route('/knowledge')
def knowledge_page():
    return render_template('knowledge.html', knowledge=knowledge_base)

# ==================== API ====================

@app.route('/api/ask', methods=['POST', 'GET'])
def api_ask():
    """API للإجابة على الأسئلة"""
    try:
        if request.method == 'POST':
            data = request.get_json()
        else:
            # للاختبار عبر المتصفح
            question = request.args.get('question', '')
            data = {"question": question}
        
        question = data.get('question', '').strip()
        print(f"📩 سؤال ورد: {question}")
        
        if not question:
            return jsonify({
                "success": False,
                "message": "الرجاء إدخال سؤال",
                "error": "empty_question"
            })
        
        # التحويل للحروف الصغيرة للبحث
        question_lower = question.lower()
        
        # 1. البحث في الأسئلة الشائعة (Q&A)
        results = []
        if 'qna' in knowledge_base:
            for qna_item in knowledge_base['qna']:
                qna_question = qna_item.get('question', '').lower()
                if (question_lower in qna_question or 
                    any(word in question_lower for word in qna_item.get('keywords', []))):
                    results.append({
                        "type": "qna",
                        "question": qna_item['question'],
                        "answer": qna_item['answer'],
                        "category": qna_item.get('category', 'عام'),
                        "score": 100
                    })
        
        # 2. البحث في الأبواب
        if 'doors' in knowledge_base and any(word in question_lower for word in ['باب', 'door']):
            door_results = []
            for door_id, door_info in knowledge_base['doors'].items():
                door_results.append({
                    "id": door_id,
                    "name": door_info.get('name', door_id),
                    "dimensions": door_info.get('dimensions', 'غير محدد'),
                    "material": door_info.get('material', 'غير محدد'),
                    "details": door_info.get('details', '')
                })
            if door_results:
                results.append({
                    "type": "doors",
                    "items": door_results,
                    "count": len(door_results)
                })
        
        # 3. البحث في النوافذ
        if 'windows' in knowledge_base and any(word in question_lower for word in ['نافذة', 'window', 'شباك']):
            window_results = []
            for window_id, window_info in knowledge_base['windows'].items():
                window_results.append({
                    "id": window_id,
                    "name": window_info.get('name', window_id),
                    "dimensions": window_info.get('dimensions', 'غير محدد'),
                    "material": window_info.get('material', 'غير محدد')
                })
            if window_results:
                results.append({
                    "type": "windows",
                    "items": window_results,
                    "count": len(window_results)
                })
        
        # 4. البحث في الأثاث
        furniture_keywords = ['طاولة', 'كنبة', 'سرير', 'خزانة', 'مكتب', 'table', 'sofa', 'bed', 'wardrobe', 'desk']
        if 'furniture' in knowledge_base and any(word in question_lower for word in furniture_keywords):
            furniture_results = []
            for furniture_id, furniture_info in knowledge_base['furniture'].items():
                furniture_results.append({
                    "id": furniture_id,
                    "name": furniture_info.get('name', furniture_id),
                    "dimensions": furniture_info.get('dimensions', 'غير محدد'),
                    "material": furniture_info.get('material', 'غير محدد'),
                    "capacity": furniture_info.get('capacity', '')
                })
            if furniture_results:
                results.append({
                    "type": "furniture",
                    "items": furniture_results,
                    "count": len(furniture_results)
                })
        
        # 5. إذا لم توجد نتائج، نعطي إجابة عامة
        if not results:
            # إجابة ذكية بناءً على نوع السؤال
            if 'كم' in question_lower or 'كيف' in question_lower or 'ما' in question_lower:
                answer = "عذراً، لا أملك إجابة دقيقة لهذا السؤال حالياً. يمكنك تجربة سؤال مثل: 'ما هي أبعاد الباب الداخلي؟' أو 'كم تبلغ مساحة غرفة النوم القياسية؟'"
            elif any(word in question_lower for word in ['مرحبا', 'اهلا', 'hello', 'hi']):
                answer = "مرحباً! 👋 أنا مساعدك الذكي في العمارة والديكور. اسألني عن أبعاد الأثاث أو مواد البناء."
            else:
                answer = "أعتذر، لا أستطيع الإجابة على هذا السؤال الآن. 💡 جرب أن تسأل عن: أبعاد الأبواب، مقاسات الأثاث، أو أنواع مواد البناء."
            
            results.append({
                "type": "general",
                "answer": answer,
                "suggestions": [
                    "ما هي أبعاد الباب الداخلي؟",
                    "كم تبلغ مساحة غرفة النوم القياسية؟",
                    "ما هي أنواع الخشب للأثاث؟"
                ]
            })
        
        return jsonify({
            "success": True,
            "question": question,
            "results": results,
            "count": len(results),
            "timestamp": datetime.now().isoformat()
        })
        
    except Exception as e:
        print(f"❌ خطأ في API: {str(e)}")
        return jsonify({
            "success": False,
            "message": f"حدث خطأ في الخادم: {str(e)}",
            "error": "server_error"
        })

@app.route('/api/stats', methods=['GET'])
def api_stats():
    """API للإحصائيات"""
    stats = {
        "doors": len(knowledge_base.get("doors", {})),
        "windows": len(knowledge_base.get("windows", {})),
        "furniture": len(knowledge_base.get("furniture", {})),
        "qna": len(knowledge_base.get("qna", [])),
        "materials": len(knowledge_base.get("materials", {})),
        "total_items": sum([
            len(knowledge_base.get("doors", {})),
            len(knowledge_base.get("windows", {})),
            len(knowledge_base.get("furniture", {})),
            len(knowledge_base.get("qna", []))
        ])
    }
    return jsonify(stats)

@app.route('/api/suggestions', methods=['GET'])
def api_suggestions():
    """API للاقتراحات"""
    suggestions = {
        "ar": [
            "ما هي أبعاد الباب الداخلي؟",
            "كم تبلغ مساحة غرفة النوم القياسية؟",
            "ما هي أفضل أنواع الأرضيات للمطبخ؟",
            "كم عدد البلاط المطلوب لغرفة ٤×٥ متر؟",
            "ما هي أنواع الخشب للأثاث؟",
            "كيف أحسب كمية الدهان للغرفة؟",
            "ما هي أبعاد طاولة الطعام لـ ٦ أشخاص؟",
            "ما الفرق بين الباب الخشبي والباب الألومنيوم؟"
        ],
        "en": [
            "What are standard door dimensions?",
            "What is dining table size for 6 people?",
            "Best materials for windows?",
            "How to calculate room area?",
            "Standard kitchen cabinet height?",
            "Difference between ceramic and porcelain tiles?",
            "How much paint for a 4x5 meter room?",
            "What are common wood types for furniture?"
        ]
    }
    return jsonify(suggestions)

# ==================== ملفات ثابتة ====================

@app.route('/static/<path:path>')
def serve_static(path):
    return send_from_directory('static', path)

# صفحة 404
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

# ==================== تشغيل التطبيق ====================

if __name__ == '__main__':
    print("="*50)
    print("🚀 خبير العمارة - النسخة المصححة")
    print("="*50)
    print("📊 إحصائيات قاعدة المعرفة:")
    print(f"   • الأسئلة الشائعة: {len(knowledge_base.get('qna', []))}")
    print(f"   • الأبواب: {len(knowledge_base.get('doors', {}))}")
    print(f"   • النوافذ: {len(knowledge_base.get('windows', {}))}")
    print(f"   • الأثاث: {len(knowledge_base.get('furniture', {}))}")
    print("="*50)
    print("🌐 المتصفح: http://localhost:5000")
    print("💬 المحادثة: http://localhost:5000/chat")
    print("="*50)
    
    app.run(debug=True, host='0.0.0.0', port=5000)





# أبسط حل: تعديل دالة search_knowledge

def search_knowledge(query):
    """بحث في قاعدة المعرفة مع منع التكرار"""
    results = []
    found_qna = False
    
    # البحث في QNA أولاً
    if 'qna' in knowledge_base:
        for qna in knowledge_base['qna']:
            if query.lower() in qna['question'].lower():
                results.append({
                    "type": "qna",
                    "data": qna
                })
                found_qna = True
                break  # نتوقف بعد أول QNA
    
    # إذا لم نجد QNA، نبحث في القوائم
    if not found_qna:
        # ... (البحث في الأبواب، النوافذ، الأثاث)
        pass
    
    return results

# ثم في api_ask نستخدم النتائج مباشرة
@app.route('/api/ask', methods=['POST'])
def api_ask():
    data = request.json
    question = data.get('question', '')
    
    results = search_knowledge(question)
    
    if results:
        return jsonify({
            "success": True,
            "results": results,  # سيكون هناك نتيجة واحدة فقط
            "timestamp": datetime.now().isoformat()
        })


