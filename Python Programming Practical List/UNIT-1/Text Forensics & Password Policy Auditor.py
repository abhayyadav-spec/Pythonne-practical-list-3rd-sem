import string
import re
paragraph = input("Enter a paragraph: ")
password = input("Enter your candidate password: ")
print("\n========== TEXT FORENSICS REPORT ==========")
words = paragraph.split()
sentences = [s for s in re.split(r'[.!?]+', paragraph) if s.strip()]
print("Total Words:", len(words))
print("Total Sentences:", len(sentences))
print("Total Characters:", len(paragraph))
uppercase = sum(1 for ch in paragraph if ch.isupper())
lowercase = sum(1 for ch in paragraph if ch.islower())
digits = sum(1 for ch in paragraph if ch.isdigit())
spaces = sum(1 for ch in paragraph if ch.isspace())
special = sum(
    1 for ch in paragraph
    if not ch.isalnum() and not ch.isspace()
)
print("\nCharacter Breakdown:")
print("Uppercase:", uppercase)
print("Lowercase:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)
palindrome_words = []
for word in words:
    clean_word = word.strip(string.punctuation).lower()
    if len(clean_word) > 1 and clean_word == clean_word[::-1]:
        palindrome_words.append(clean_word)
print("\nPalindrome Words:", palindrome_words)
reversed_words = [word[::-1] for word in words]
print("Reversed Words:", reversed_words)
email_pattern = r'[\w.-]+@[\w.-]+\.\w+'
masked_text = re.sub(
    email_pattern,
    lambda m: m.group(0)[:2] + "****@" + m.group(0).split("@")[1],
    paragraph
)
phone_pattern = r'\b\d{10}\b'
masked_text = re.sub(
    phone_pattern,
    lambda m: m.group(0)[:2] + "******" + m.group(0)[-2:],
    masked_text
)
print("\nMasked Preview:")
print(masked_text)
print("\n========== PASSWORD SECURITY AUDIT ==========")
rules = {
    "Length >= 10": len(password) >= 10,
    "Mixed Case": any(c.isupper() for c in password)
                  and any(c.islower() for c in password),
    "Contains Digit": any(c.isdigit() for c in password),
    "Contains Symbol": any(
        not c.isalnum() and not c.isspace() for c in password
    ),
    "No Spaces": not any(c.isspace() for c in password)
}
score = 0
for rule, result in rules.items():
    print(rule, ":", "PASS" if result else "FAIL")
    if result:
        score += 1
print("\nPassword Strength:", score, "/ 5")
if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")