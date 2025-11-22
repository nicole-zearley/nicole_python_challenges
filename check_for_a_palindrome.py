import re

def is_palindrome (input:str) -> bool:
    normalized_input= re.sub(r'[.,?!;:]','', input.lower().strip())
    return normalized_input[::-1]==normalized_input
print(is_palindrome ("kayak!!?;:..,"))