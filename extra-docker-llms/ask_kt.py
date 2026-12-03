# 같은 폴더의 ask_ollama.py에서 요청·출력 함수를 가져옵니다.
from ollama_api import ask_ollama


# KT 믿:음에 보낼 문의를 바꾸려면 아래 QUESTION의 문장을 수정하세요.
MODEL = "hf.co/mykor/Midm-2.0-Mini-Instruct-gguf:Q4_K_M"
# MODEL = "qwen2.5:0.5b"
QUESTION = "오늘 기분이 좋아"


if __name__ == "__main__":
    response = ask_ollama(MODEL, QUESTION)
    print("답변:", response)
