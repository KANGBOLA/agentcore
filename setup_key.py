"""API 키 설정 스크립트"""
key = input("Anthropic API Key를 붙여넣고 Enter: ")
print(f"입력된 키 길이: {len(key)}자")
if len(key) < 50:
    print("경고: 키가 너무 짧습니다! Anthropic Console에서 전체 키를 복사해주세요.")
    print("https://console.anthropic.com/settings/keys")
else:
    with open(".env", "w", encoding="utf-8") as f:
        f.write(f"# AgentCore API Keys\n")
        f.write(f"ANTHROPIC_API_KEY={key}\n")
        f.write(f"OPENAI_API_KEY=\n")
    print("저장 완료!")
