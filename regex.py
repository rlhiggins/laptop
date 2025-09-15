import re

input_text = "232.0.10.255"
pattern = re.compile(r"^232\.0\.(?:[0-9]|1[0-5])\.(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])$", re.IGNORECASE)
print("PATTERN MATCH VALUE")
ismatch = pattern.match(input_text)
print(ismatch)

print(format(ismatch.group(0)))