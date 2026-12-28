from google import genai

client = genai.Client()
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="اشرح لي مفهوم البرمجة الكائنية في جملتين",
)
print(response.text)