import base64

def base64_encode(text):
    return base64.b64encode(text.encode()).decode()

def base64_decode(text):
    return base64.b64decode(text.encode()).decode()

def rot13(text):
    result = ""
    for c in text:
        if c.isalpha():
            shift = 13
            base = 'a' if c.islower() else 'A'
            result += chr((ord(c) - ord(base) + shift) % 26 + ord(base))
        else:
            result += c
    return result

def xor_encode(text, key=5):
    return ''.join(chr(ord(c) ^ key) for c in text)

# ✅ NEW MULTI-LAYER FUNCTIONS

def rot13_base64(text):
    r = rot13(text)
    return base64_encode(r)

def xor_base64(text, key=5):
    x = xor_encode(text, key)
    return base64_encode(x)

# Test block
if __name__ == "__main__":
    text = "hello_world"

    print("Base64:", base64_encode(text))
    print("ROT13:", rot13(text))
    print("XOR:", xor_encode(text))

    print("ROT13 + Base64:", rot13_base64(text))
    print("XOR + Base64:", xor_base64(text))
