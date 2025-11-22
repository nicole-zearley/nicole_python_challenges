def caesar_cipher(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            start = ord('a') if char.islower() else ord('A')
            shifted_char_code = (ord(char) - start + shift) % 26 + start
            result += chr(shifted_char_code)
        else:
            result += char
    return result
input_text = "Hello World!"
shift_amount = 3
encrypted_text = caesar_cipher(input_text, shift_amount)
print(f"Original text: {input_text}")
print(f"Encrypted text: {encrypted_text}")