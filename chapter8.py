# """
# # Escape Sequences
# spam = 'Say hi to Bob\'s mother.'
# print(spam)
# print('It\'s me sujan \n and now i want to improve my coading skills.')
# print('c:\\User\\Sujan\\Documents\\Python')
# print("pressure is privilege\"")
# print("sujan\tshrestha")

# # Raw String
# print(r'The file is in C:\Users\Alice\Desktop')
# print(r'It\'s me sujan \n a Btech student')

# # "Multiline String"
# print(''' Hi it\'s me sujan shrestha
# i love to do hardwork and i belive in pressure is privilege
# now iam working on such environment ''')


# print('''Dear sir,
# \t\t subject: Asking for job opportunity in your company
# Respectfully, 
# \t\t I want to request you that currently iam searching for job opportunity
# your fathful people
# SUJAN SHRESTHA''')


# '''

# THis is a multiline comment and note that
# this sentences will not going to print and
# also not showing any error. It work perfectly
# '''


# # Indexes and Slices

# Greeting = 'Hello, Good Morning everyone'
# print(Greeting[ : ]) #It will print all the text
# print(Greeting[0:6]) #It will print only Hello
# print(Greeting[ : : -1])

# # The in and not in Operators

# Hello = 'This is hello word'
# print('This' in Hello )
# print('This' is Hello)

# name = 'sujan'
# my_name = 'sujan'
# print(name is my_name)

# # F-Strings
# print(f'My name is {name}')

# # F-String Alternatives: %s and format()

# print('My name is %s' %(name) )


# # Useful String Methods
# print('How are you?')
# feeling = input()
# if feeling.lower() == 'great':
#     print('I feel great too.')
# else:
#     print('I hope the rest of your day is good.')


# 'hello'.isalpha()
# 'hello123'.isalpha()
# 'hello123'.isalnum()
# 'hello'.isalnum()
# '123'.isdecimal()
# '    '.isspace()
# 'This Is Title Case'.istitle()


# while True:
#     print('Enter your age:')
#     age = input()
#     if age.isdecimal():
#         break
#     print('Please enter a number for your age.')

# while True:
#     print('Select a new password (letters and numbers only):')
#     password = input()
#     if password.isalnum():
#         break
#     print('Passwords can only have letters and numbers.')


# # Checking the Start or End of a String
# name = "sujan shrestha"
# print(name.startswith("sujan"))

# 'Hello, world!'.endswith('world!')
# 'abc123'.startswith('abcdef')
# 'abc123'.endswith('12')
# 'Hello, world!'.startswith('Hello, world!')
# 'Hello, world!'.endswith('Hello, world!')


# """

# # Joining and Splitting Strings
# my_list = ['cats', 'rats', 'bats']
# print(','.join(my_list))
# print(list(''.join('my name is sujan')))

# my_name = "sujan shrestha"
# print("-".join(my_name.split(" ")))

# Justifying and Centering Text
print("Hello".rjust(10))
print("Hello".ljust(10))
print("Hello".rjust(10, "*"))
print("Hello".ljust(10, "*"))
print("Hello".center(20, '='))

# Removing Whitespace

name = "      sujan"
print(name)
print(name.strip())
print(name.rstrip())
print(name.lstrip())
print('sujansujansujansujansujansujan'.strip('suja'))

# Numeric Code Points of Characters

print(ord('A'))
print(chr(65))


# Copying and Pasting Strings
# import pyperclip
# pyperclip.copy("Hello world")
# print(pyperclip.paste())

import pyperclip
alt_text = pyperclip.paste()
make_uppercase = False
for character in alt_text:
    # Go through each character and add it to alt_text:
    if make_uppercase:
        alt_text += character.upper()
    else:
        alt_text += character.lower()

    # Set make_uppercase to its opposite value:
    make_uppercase = not make_uppercase
pyperclip.copy(alt_text)  # Put the result on the clipboard.
print(alt_text)  # Print the result on the screen too.


