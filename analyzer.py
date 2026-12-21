print("hello, phishing analyzer")

file = open("samples/phishing1.txt", "r", encoding="utf-8")
email_text = file.read()
print(email_text)

pressure_words = ["urgent", "immediately", "act now", "suspended"]

for word in pressure_words:
    if word in email_text.lower():
        print("warning : the phrase " + word + " is found")
