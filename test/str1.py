str = "   안녕 하세요   "

print(len(str))
print(len(str.strip()))

# "안녕 하세요"
str2 = str.strip()

print(str2[1:4])

str3 = "AbcD"
print(str3.lower())
print(str3.upper())

str4 = "안녕하세요. 반갑습니다."
print(str4.replace("안녕하세요", "Hello"))

str5 = "안녕하세요, 오늘은, 기분이, 좋습니다."
str5_list = str5.split(",")
print(str5_list)

str6 = ["2026","06", "15"]
new_str6 = "-".join(str6)
print(new_str6)

text = "안녕하세요. 오늘은 날씨가 좋습니다."
print(text.find("내일"))  
print(text.find("어제"))  
print(text.count("내일"))  
print(text.count("어제"))