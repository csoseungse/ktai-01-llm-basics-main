from gemini_api import call_model


def app():
    # 사용자 입력 받기
    user_input = input("사용자 입력: ")

    # Gemini 모델 호출
    response = call_model(user_input)

    # 응답 출력
    print("Gemini 모델 응답:", response)

if __name__ == "__main__":
    app()