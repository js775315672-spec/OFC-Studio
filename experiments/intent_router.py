"""Conservative experimental bilingual intent router; never authorizes execution."""
import re
from route_policy import route

ACTION = re.compile(r'다운로드|업로드|실행|저장|수정|삭제|검색|download|upload|execute|save|delete|search', re.I)
EXPLAIN = re.compile(r'설명해|무엇인가|뜻이 뭐|explain|what is|define', re.I)
NEGATE = re.compile(r'하지 마|하지마|하지 말|do not|don.t|without', re.I)

def classify(prompt: str):
    action, explain = bool(ACTION.search(prompt)), bool(EXPLAIN.search(prompt))
    if not prompt.strip() or NEGATE.search(prompt) or action == explain:
        return route(requires_tool=None)
    return route(requires_tool=action)

if __name__ == '__main__':
    cases = [('파일 다운로드해','agent'),('explain gravity','direct'),('검색하지 마','clarify'),('','clarify'),('실행 방법 설명해','clarify'),('save this file','agent'),('중력 설명해','direct'),('hello','clarify')]
    for prompt, expected in cases:
        assert classify(prompt).value == expected, prompt
    print(f'{len(cases)}/{len(cases)} passed')
