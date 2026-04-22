import google.generativeai as genai
import os
from src.utils.prompts import build_prompt
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")

def generate_response(context, query):
    prompt = build_prompt(context, query)
    response = model.generate_content(prompt)
    return response.text