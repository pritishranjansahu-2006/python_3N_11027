# Name: <Your Name> | Roll No: <Your Roll No> | Unit 1 | Q1.2
# Text Forensics & Password Policy Auditor

text = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")
email = input("Enter an email to mask: ")
phone = input("Enter a phone number to mask: ")

words = text.split()
clean = [w.strip(".,!?;:'\"()").lower() for w in words]
sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]

upper = sum(c.isupper() for c in text)
lower = sum(c.islower() for c in text)
digits = sum(c.isdigit() for c in text)
spaces = sum(c.isspace() for c in text)
special = len(text) - upper - lower - digits - spaces

palindromes = sorted({w for w in clean if len(w) > 1 and w == w[::-1]})
reversed_words = [w[::-1] for w in words]

# masking using slicing
at = email.find("@")
masked_email = email[0] + "*" * (at - 2) + email[at - 1:] if at > 2 else email
masked_phone = "*" * (len(phone) - 4) + phone[-4:]

print("\n===== TEXT REPORT =====")
print("Word count        :", len(words))
print("Sentence count    :", len(sentences))
print("Uppercase letters :", upper)
print("Lowercase letters :", lower)
print("Digits            :", digits)
print("Special symbols   :", special)
print("Spaces            :", spaces)
print("Palindrome words  :", palindromes if palindromes else "None")
print("Reversed words    :", " ".join(reversed_words))
print("Masked email      :", masked_email)
print("Masked phone      :", masked_phone)

# password rules
rules = {
    "Length >= 10": len(password) >= 10,
    "Has upper and lower case": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Has a digit": any(c.isdigit() for c in password),
    "Has a symbol": any(not c.isalnum() and not c.isspace() for c in password),
    "No spaces": " " not in password,
}
score = sum(rules.values())

print("\n===== PASSWORD AUDIT =====")
for rule, ok in rules.items():
    print(f"{'PASS' if ok else 'FAIL'}  {rule}")
print(f"Strength score: {score}/5")
if score <= 2:
    print("Verdict: Weak")
elif score <= 4:
    print("Verdict: Medium")
else:
    print("Verdict: Strong")
