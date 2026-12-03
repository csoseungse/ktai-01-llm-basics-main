from gemini_api import  call_gemini_model


def app():
    "사용자 입력을 받아서 Gemini 모델에 전달하고, 결과를 출력하는 간단한 애플리케이션입니다."   
    while True:
        user_input = input("사용자 입력 (질문을 입력하세요): ")
        if user_input.lower() == "exit":
            print("프로그램을 종료합니다.")
            break

        # Gemini 모델에 사용자 입력 전달
        response = call_gemini_model(user_input)

        # 결과 출력
        print("사용자 입력:", user_input)   
        print("Gemini 모델 응답:", response)

if __name__ == "__main__":
    app()