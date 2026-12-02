from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash"
)

question = "광합성이란 무엇인가?"

correct_answer = "식물이 빛에너지를 이용하여 유기물을 합성하는 과정"

student_answer = "식물이 햇빛을 이용해서 양분을 만드는 과정"

max_score = 20


prompt = f"""
당신은 시험지를 채점하는 교사입니다.

문제: {question}
모범 답안: {correct_answer}
학생 답안: {student_answer}
배점: {max_score}점

채점 기준:
- 빛에너지를 이용한다는 내용: 10점
- 유기물을 합성한다는 내용: 10점
- 표현이 다르더라도 의미가 같으면 정답으로 인정합니다.

학생의 답안을 채점하고 점수와 채점 근거를 알려주세요.
"""

print("Gemini API 호출시작")

response = llm.invoke(prompt)

print("Gemini API 응답수신")
print(response.content)