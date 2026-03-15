import re

print("Email Extractor")

# Read the text file
file = open("input.txt", "r")
data = file.read()

# Find email addresses
emails = re.findall(r"\S+@\S+", data)

# Write emails to another file
out = open("emails.txt", "w")

for e in emails:
    out.write(e + "\n")

file.close()
out.close()

print("Emails saved in emails.txt")