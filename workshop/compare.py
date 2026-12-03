# Gemini가 광고 문구 초안을 만들고 OpenAI가 검수·수정합니다.
from api import call_model
from gemini_api import call_gemini


def app():
    while True:
        user_input = input("상품이나 서비스 설명을 입력하세요 (종료: exit/quit): ").strip()
        if user_input.lower() in {"exit", "quit"}:
            print("프로그램을 종료합니다.")
            break
        if not user_input:
            print("입력값이 없습니다. 다시 입력하세요.")
            continue

        draft_prompt = (
            "다음 상품이나 서비스 설명을 바탕으로 짧은 광고 문구 초안을 작성하세요. "
            "설명에 없는 가격, 혜택, 성능, 보장 내용을 지어내지 마세요.\n\n"
            f"설명: {user_input}"
        )
        print("\nGemini가 초안을 작성하고 있습니다...")
        draft = call_gemini(draft_prompt)

        review_prompt = (
            "광고 문구 편집자로서 아래 초안을 다듬으세요. "
            "간결하고 자연스럽게 쓰고, 사실로 확인되지 않은 주장은 추가하지 마세요. "
            "수정된 문구만 답하세요.\n\n"
            f"초안:\n{draft}"
        )
        print("OpenAI가 초안을 검수하고 있습니다...")
        final = call_model(review_prompt)

        print(f"\n[Gemini 초안]\n{draft}")
        print(f"\n[OpenAI 검수 후 문구]\n{final}\n")


if __name__ == "__main__":
    app()
