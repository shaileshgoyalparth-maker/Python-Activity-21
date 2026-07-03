# Take input of the word
string = input("Please enter your own word: ")
# Take input of a character
char = input("Please enter your own Character: ")
i = 0
count = 0
# Loop will find the occuerence of character
while(i < len(string)): # String operation

    if(string[i] == char): # Condition 1
        count = count + 1
    i = i + 1

# Display the result
print("The total Number of Times", char," has occured = ", count)