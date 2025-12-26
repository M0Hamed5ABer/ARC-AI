# convert_model.py - لتحويل النموذج إذا لزم الأمر

import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
import os

def check_and_convert_model():
    """فحص وتحويل النموذج إذا لزم الأمر"""
    
    model_dir = "architecture_model"
    
    if not os.path.exists(model_dir):
        print(f"❌ المجلد {model_dir} غير موجود")
        return
    
    print(f"📁 فحص محتويات {model_dir}:")
    files = os.listdir(model_dir)
    for f in files:
        print(f"  - {f}")
    
    # إذا كان هناك ملفات safetensors
    safetensor_files = [f for f in files if f.endswith('.safetensors')]
    if safetensor_files:
        print(f"\n✅ وجدت ملفات safetensors: {safetensor_files}")
        print("⚠️ قد تحتاج لتحميلها بطريقة خاصة")
        
        try:
            # محاولة تحميل باستخدام safetensors
            from safetensors import safe_open
            from transformers import GPT2Config, GPT2LMHeadModel
            
            print("🔄 جاري تحويل safetensors إلى pytorch...")
            
            # تحميل config أولاً
            config = GPT2Config.from_pretrained(model_dir)
            model = GPT2LMHeadModel(config)
            
            # تحميل الأوزان من safetensors
            safetensor_file = os.path.join(model_dir, safetensor_files[0])
            
            with safe_open(safetensor_file, framework="pt", device="cpu") as f:
                state_dict = {}
                for key in f.keys():
                    state_dict[key] = f.get_tensor(key)
            
            # تحميل الأوزان
            model.load_state_dict(state_dict)
            
            # حفظ بصيغة pytorch
            torch.save(model.state_dict(), os.path.join(model_dir, "pytorch_model.bin"))
            print("✅ تم التحويل وحفظ النموذج بصيغة pytorch_model.bin")
            
        except Exception as e:
            print(f"❌ خطأ في التحويل: {e}")
    
    # إذا كان هناك ملف model.safetensors أو مشابه
    elif "model.safetensors" in files:
        print("\n🔧 اكتشفت نموذج safetensors...")
        print("جرب هذا الكود لتحميله:")
        
        convert_code = """
# كود تحميل نموذج safetensors
from transformers import AutoTokenizer, AutoModelForCausalLM
from safetensors import safe_open
import torch

model_dir = "architecture_model"

# 1. تحميل tokenizer
tokenizer = AutoTokenizer.from_pretrained(model_dir)

# 2. تحميل config
from transformers import AutoConfig
config = AutoConfig.from_pretrained(model_dir)

# 3. إنشاء نموذج فارغ
model = AutoModelForCausalLM.from_config(config)

# 4. تحميل الأوزان من safetensors
state_dict = {}
with safe_open(f"{model_dir}/model.safetensors", framework="pt", device="cpu") as f:
    for key in f.keys():
        state_dict[key] = f.get_tensor(key)

# 5. تحميل الأوزان للنموذج
model.load_state_dict(state_dict)

# 6. حفظ بصيغة pytorch (اختياري)
torch.save(model.state_dict(), f"{model_dir}/pytorch_model.bin")

print("✅ تم تحميل النموذج!")
"""
        print(convert_code)

if __name__ == "__main__":
    check_and_convert_model()