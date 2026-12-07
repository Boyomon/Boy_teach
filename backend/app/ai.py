from openai import AsyncOpenAI
from .config import settings
GUIDANCE={"Matematika":"Misolni qadamma-qadam yech va formulani tushuntir.","Fizika":"Formula, birlik va fizik mazmunni tushuntir.","Kimyo":"Reaksiya va tenglamalarni maktab darajasida izohla.","Ingliz tili":"Grammatika va lug'atni misollar bilan tushuntir.","Tarix":"Voqealarni davr, sabab va natija bo'yicha tushuntir."}
async def answer_question(grade:int,subject:str,question:str)->str:
    if not settings.openai_api_key:
        return f"DEMO REJIM: OPENAI_API_KEY ulanmagan. .env fayliga kalitni kiriting. Fan: {subject}; sinf: {grade}. Savol: {question}"
    client=AsyncOpenAI(api_key=settings.openai_api_key)
    instructions=(f"Sen EDU AI virtual ustozisan. 5–11-sinf o'quvchisiga mos, xavfsiz va hurmatli javob ber. "
      f"Sinf: {grade}; fan: {subject}. {GUIDANCE.get(subject,'Mavzuni sodda, aniq va misollar bilan tushuntir.')} "
      "O'zbek tilida javob ber. Bilmasang to'qima. Yechimni bosqichma-bosqich tushuntir. "
      "Shaxsiy ma'lumot so'rama. Xavfli yoki nomaqbul so'rovlarga xavfsiz javob ber.")
    response=await client.responses.create(model=settings.ai_model,instructions=instructions,input=question)
    return response.output_text
