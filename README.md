# agent_project

مجموعة سكربتات بايثون بسيطة Gemini API  (Agents) أستدعاء الوكيل وبناء شخصيات وأدوار محددة باستخدام مكتبة `google-genai`.

## محتويات المشروع
- `basic01.py` — استدعاء أساسي للنموذج `gemini-3.5-flash-lite` عبر `models.generate_content`.
- `persona02.py` — مثال على تخصيص مدرب الوكيل وشخصيته باستخدام `system_instruction` و`GenerateContentConfig`.

## المتطلبات والإعداد
1. تثبيت المكتبة الرسمية:
   ```bash
   pip install google-genai
2. ضبط مفتاح API كمتغير بيئة (لا تضع المفتاح داخل ملفات الكود):
• PowerShell (Windows):
$env:GEMINI_API_KEY="YOUR_API_KEY"
3.التشغيل
python basic01.py
python persona02.py
ملاحظة حول عرض العربية في Windows PowerShell
قد تظهر الحروف العربية مفصولة أو معكوسة في طرفية ويندوز بسبب إعدادات العرض؛ ولعرضها بوضوح يمكن حفظ المخرجات في ملف نصي وفتحها في VS Code:
$env:PYTHONUTF8="1"
python persona02.py | Out-File -FilePath output.txt -Encoding utf8
code .\output.txt
_____________________________________________________________________________________
# agent_project

A small set of Python scripts for moving from a basic Gemini API call to persona-based agents using the `google-genai` SDK.

## Project Files
- `basic01.py` — Basic call using `models.generate_content`.
- `persona02.py` — Persona-driven agent using `system_instruction`.

## Setup
1. Install the SDK:
   ```bash
   pip install google-genai
   
2. Set your API key as an environment variable (do not hardcode it in source files):
  $env:GEMINI_API_KEY="YOUR_API_KEY"
  
3. Run
python basic01.py
python persona02.py

Arabic Display Note (Windows PowerShell)
If Arabic text appears disconnected or reversed in PowerShell, export the output to a UTF-8 file and open it in VS Code:

$env:PYTHONUTF8="1"
python persona02.py | Out-File -FilePath output.txt -Encoding utf8
code .\output.txt
