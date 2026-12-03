from api import call_model


def app():
    """메인화면"""
    while True:
        user_input = input("사용자 입력: ")
        if not user_input.strip():
            print("입력값이 없습니다. 다시 입력하세요.")
            continue
        if user_input.lower() == "q":
            print("프로그램을 종료합니다.")
            break
        response = call_model(user_input)
        print(f"질문 내용: {user_input}")
        print(f"모델 응답: {response}")

if __name__ == "__main__":
    app()