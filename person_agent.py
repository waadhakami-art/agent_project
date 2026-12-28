from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction="أنت مدرّب برمجة بايثون صبور ومبسّط. تشرح المفاهيم للمبتدئين باللغة العربية الواضحة، وتستخدم أمثلة قصيرة جدًا من الحياة اليومية، ولا تطيل الإجابة عن 4 أسطر."
    ),
    contents="اشرح لي مفهوم المتغيرات (Variables)",
)

print(response.text)