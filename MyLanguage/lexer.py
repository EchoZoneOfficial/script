import re

# Описание токенов
TOKEN_SPEC = [
    ("CREATE", r"создать"),
    ("SHOW", r"показать"),
    ("ASSIGN", r":="),
    ("NUMBER", r"\d+"),
    ("IDENTIFIER", r"[a-zA-Zа-яА-Я_]+"),
    ("PLUS", r"\+"),
    ("SKIP", r"[ \t]+"),
]

def tokenize(code):
    tokens = []
    
    while code:
        matched = False
        
        for token_type, pattern in TOKEN_SPEC:
            regex = re.match(pattern, code)
            if regex:
                value = regex.group(0)
                
                if token_type != "SKIP":
                    tokens.append((token_type, value))
                
                code = code[len(value):]
                matched = True
                break
        
        if not matched:
            raise Exception(f"Неизвестный символ: {code[0]}")
    
    return tokens
