import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# ✅ Use one of the supported models you listed earlier
model = genai.GenerativeModel("models/gemini-2.5-flash")

response = model.generate_content("Hello Gemini, say hi Manjima if you are working!")

print(response.text)
