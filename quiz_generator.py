import os
import json
import google.generativeai as genai
from dotenv import load_dotenv


load_dotenv()

genai.configure(
api_key=os.getenv("GEMINI_API_KEY")
)


model = genai.GenerativeModel(
"gemini-2.5-flash"
)


def generate_quiz(topic):


    prompt = f"""
Generate exactly 5 MCQ questions about {topic}.

Each question should have

question

4 options

correct_answer


Return ONLY valid JSON.

Example


[
{{
"question":"What is AI?",

"options":["Option1","Option2","Option3","Option4"],

"correct_answer":"Option2"

}}
]

"""



    response = model.generate_content(prompt)


    text=response.text


    text=text.replace("```json","")

    text=text.replace("```","")


    return json.loads(text)
