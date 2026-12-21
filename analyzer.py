import re

print("hello, phishing analyzer")
score = 0

file = open("samples/phishing1.txt", "r", encoding="utf-8")
email_text = file.read()
print(email_text)

pressure_words = ["urgent", "immediately", "act now", "suspended"]

for word in pressure_words:
    if word in email_text.lower():
        print("warning : the phrase " + word + " is found")
        score += 1

print("pressure words found: " , score)

if "http://" in email_text.lower():
    print("warning: link not encrypted")

if re.search(r"https?://\d", email_text):
    print("warning: link uses number addresses")

for line in email_text.splitlines():
    if line.startswith("From:"):
        from_line = line.lower()

        if "microsoft" in from_line and "@microsoft.com" not in from_line:
            print("warning: sender says they from microsoft but they arent")

