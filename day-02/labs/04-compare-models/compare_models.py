Read skill `python-fact-grounded-coding`
Completed with input: {"skill":"python-fact-grounded-coding"}

저장소의 두 API 파일이 각각 어떤 역할을 하는지 확인한 뒤, 현재 코드에 맞춰 연결 흐름과 실행 방법을 설명하겠습니다.

Read 
Completed with input: {
  "path": "C:\\Users\\EZ\\Downloads\\ktai-01-llm-basics-main\\ktai-01-llm-basics-main\\workshop\\api.py"
}

Read 
Completed with input: {
  "path": "C:\\Users\\EZ\\Downloads\\ktai-01-llm-basics-main\\ktai-01-llm-basics-main\\workshop\\gemini_api.py"
}

Read 
Completed with input: {
  "path": "C:\\Users\\EZ\\Downloads\\ktai-01-llm-basics-main\\ktai-01-llm-basics-main\\requirements.txt"
}

Read 
Completed with input: {
  "path": "C:\\Users\\EZ\\Downloads\\ktai-01-llm-basics-main\\ktai-01-llm-basics-main\\workshop\\ask_gemini.py"
}

"Read" failed
Completed with input: {
  "path": "C:\\Users\\EZ\\Downloads\\ktai-01-llm-basics-main\\day-02\\04-compare-answers\\README.md"
}
Tool execution failed: Path does not exist

"Read" failed
Completed with input: {
  "path": "C:\\Users\\EZ\\Downloads\\ktai-01-llm-basics-main\\day-02\\03-connect-gemini\\README.md"
}
Tool execution failed: Path does not exist

"Read" failed
Completed with input: {
  "path": "C:\\Users\\EZ\\Downloads\\ktai-01-llm-basics-main\\workshop\\gpt_chat.py"
}
Tool execution failed: Path does not exist

"Search" failed
Tool execution failed: Search paths do not exist: C:\Users\EZ\Downloads\ktai-01-llm-basics-main\workshop, C:\Users\EZ\Downloads\ktai-01-llm-basics-main\day-02

Read 
Completed with input: {
  "path": "C:\\Users\\EZ\\Downloads\\ktai-01-llm-basics-main\\ktai-01-llm-basics-main\\day-02\\04-compare-answers\\README.md"
}

Read 
Completed with input: {
  "path": "C:\\Users\\EZ\\Downloads\\ktai-01-llm-basics-main\\ktai-01-llm-basics-main\\day-02\\03-connect-gemini\\README.md"
}

Read 
Completed with input: {
  "path": "C:\\Users\\EZ\\Downloads\\ktai-01-llm-basics-main\\ktai-01-llm-basics-main\\workshop\\gpt_chat.py"
}

Search for `call_model|call_gemini|OPENAI_MODEL|GEMINI_MODEL`

Read 
Completed with input: {
  "path": "C:\\Users\\EZ\\Downloads\\ktai-01-llm-basics-main\\ktai-01-llm-basics-main\\day-02\\labs\\04-compare-models\\compare_models.py"
}

Search for `\.env|GEMINI_API_KEY|OPENAI_API_KEY`

OpenAI의 `api.py`와 Gemini의 `gemini_api.py`를 한 파일에서 불러와 **같은 프롬프트를 각각 전달**하면 두 답변을 비교할 수 있습니다. 이 저장소에는 이미 그 예제가 `compare_models.py`에 있습니다. 각각 `call_model()`과 `call_gemini()`를 호출하고, 결과도 JSON 파일로 저장합니다.

실행은 저장소 최상위 폴더에서 하세요.

```powershell
.\.venv\Scripts\python.exe day-02\labs\04-compare-models\compare_models.py
```

먼저 최상위 `.env`에 두 서비스의 키와 모델 ID를 설정하고, `requirements.txt`의 라이브러리가 설치되어 있어야 합니다. 실행할 때마다 두 API에 각각 요청이 발생할 수 있으니 가상 질문을 사용하세요. 키는 코드에 직접 넣거나 공유하지 마세요.

`workshop` 폴더의 `api.py`와 `gemini_api.py`를 직접 쓸 경우에도 두 함수의 사용법은 같습니다. 다만 두 파일의 `.env` 경로 설정이 저장소 최상위가 아니라 그 상위 폴더를 가리키므로, 최상위 `.env`를 쓰려면 두 파일에서 `parents[2]`를 `parents[1]`로 바꿔야 합니다.