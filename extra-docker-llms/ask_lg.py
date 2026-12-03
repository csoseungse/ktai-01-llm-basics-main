# 같은 폴더의 ask_ollama.py에서 요청·출력 함수를 가져옵니다.
from ollama_api import ask_ollama 


# LG EXAONE에 보낼 문의를 바꾸려면 아래 QUESTION의 문장을 수정하세요.
MODEL = "hf.co/LGAI-EXAONE/EXAONE-4.0-1.2B-GGUF:Q4_K_M"
QUESTION = "이번 달 요금이 지난달보다 많이 나왔어요."
INSTRUCTION = "고객의 질문의 감정을 알려줘 단 반드시 꼭 '부정' 또는 '긍정'으로만 대답해줘"
prompt = f"{INSTRUCTION}\n문의: {QUESTION}"

if __name__ == "__main__":
    response = ask_ollama(MODEL, prompt)
    print("답변:", response)
