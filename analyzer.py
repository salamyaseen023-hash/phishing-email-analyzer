import re

print("hello, phishing analyzer")
score = 0

filename = input("enter a email file you want to put in?")
file = open(filename, "r", encoding="utf-8")

email_text = file.read()
print(email_text)

pressure_words = ["urgent", "immediately", "act now", "suspended"]

for word in pressure_words:
    if word in email_text.lower():
        print("warning : the phrase " + word + " is found")
        score += 1



if "http://" in email_text.lower():
    print("warning: link not encrypted")
    score += 1

if re.search(r"https?://\d", email_text):
    print("warning: link uses number addresses")
    score += 1

for line in email_text.splitlines():
    if line.startswith("From:"):
        from_line = line.lower()

        if "microsoft" in from_line and "@microsoft.com" not in from_line:
            print("warning: sender says they from microsoft but they arent")
            score += 1

print("total warnings:" , score)

if score >= 4:
    print("verdict High Risk")
elif score >= 2:
    print("verdict Medium")
else:
    print("verdict low")