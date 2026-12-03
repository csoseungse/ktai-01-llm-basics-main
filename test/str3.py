# text = "오늘 밥 뭐먹지" 
# text = "오늘 날씨 좋네"
text= "내일 옷을 뭐 입지"

if any(keyword in text for keyword in ["밥", "점심", "저녁"]):
    print("KT LLM에 물어 본다")
elif any(keyword in text for keyword in ["날씨", "구름"]):
    print("GPT LLM에 물어 본다")
elif any(keyword in text for keyword in ["옷", "패션"]):
    print("GET LLM에 물어 본다")