# utils.py - وظائف مساعدة

import json
import os
from datetime import datetime

def load_json_file(filepath):
    """تحميل ملف JSON بأمان"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"⚠️ الملف {filepath} غير موجود")
        return {}
    except json.JSONDecodeError as e:
        print(f"❌ خطأ في تنسيق JSON: {e}")
        return {}

def save_json_file(data, filepath):
    """حفظ بيانات في ملف JSON"""
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"❌ خطأ في الحفظ: {e}")
        return False

def search_in_data(data, query, search_fields=None):
    """بحث في البيانات"""
    results = []
    query_lower = query.lower()
    
    def recursive_search(obj, path=""):
        if isinstance(obj, dict):
            for key, value in obj.items():
                if search_fields and key not in search_fields:
                    continue
                
                new_path = f"{path}.{key}" if path else key
                
                # البحث في المفاتيح
                if query_lower in str(key).lower():
                    results.append(f"🔍 وجدت في المفتاح: {new_path}")
                
                # البحث في القيم
                if isinstance(value, str) and query_lower in value.lower():
                    results.append(f"📄 {new_path}: {value}")
                elif isinstance(value, (dict, list)):
                    recursive_search(value, new_path)
        
        elif isinstance(obj, list):
            for i, item in enumerate(obj):
                new_path = f"{path}[{i}]"
                recursive_search(item, new_path)
    
    recursive_search(data)
    return results

def calculate_materials(room_length, room_width, tile_size=60, paint_coverage=10):
    """حساب المواد المطلوبة"""
    area = room_length * room_width
    
    # حساب البلاط
    tile_area = (tile_size / 100) ** 2  # تحويل سم إلى متر
    tiles_needed = area / tile_area
    tiles_with_waste = tiles_needed * 1.1
    
    # حساب الدهان (افتراض 2.5م ارتفاع)
    wall_area = 2 * (room_length + room_width) * 2.5
    paint_needed = wall_area / paint_coverage
    
    return {
        "room_area": f"{area:.2f} م²",
        "tiles": f"{tiles_needed:.0f} قطعة (مع الهدر: {tiles_with_waste:.0f})",
        "paint": f"{paint_needed:.1f} لتر"
    }