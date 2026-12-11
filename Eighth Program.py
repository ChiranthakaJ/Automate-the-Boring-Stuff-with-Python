"""The example program below demonstrates a while loop that continues to prompt the user for their name until they type 'your name'.
In simple terms, until the user inputs the exact string 'your name', the program will keep asking for their name. Once the correct input is received, it will print a thank you message and exit the loop."""

name = ''
while name != 'your name':
    print('Please type your name.')
    name = input('>')
print('Thank you!')