string = input("Enter a text: ").lower()

char = input("Enter the Character you would like to count: ").lower()

i = 0
count = 0

while i < len(string):
    if string[i] == char:
        count = count + 1
    i = i + 1

print("The total amount of times your chosen character appears in the text is ", count)