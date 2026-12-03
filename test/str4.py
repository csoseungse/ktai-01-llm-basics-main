# text = "오늘 밥 뭐먹지" 
# text = "오늘 날씨 좋네"
text= "고객의 답변은 부정적인 감정을 갖고 잇어"

if any(keyword in text for keyword in ["부정", "부정적", "NEGATIVE"]):
    print("부정")
elif any(keyword in text for keyword in ["긍정", "positive"]):
    print("긍정")
else:
    print("나도 모르겟어요")