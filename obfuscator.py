import random

def random_insertion(text):
    chars = "!@#$%"
    return ''.join(c + random.choice(chars) for c in text)

def split_and_join(text):
    return "+".join(list(text))

def reverse_text(text):
    return text[::-1]
