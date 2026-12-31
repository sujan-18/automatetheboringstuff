# Escape Sequences
spam = 'Say hi to Bob\'s mother.'
print(spam)
print('It\'s me sujan \n and now i want to improve my coading skills.')
print('c:\\User\\Sujan\\Documents\\Python')
print("pressure is privilege\"")
print("sujan\tshrestha")

# Raw String
print(r'The file is in C:\Users\Alice\Desktop')
print(r'It\'s me sujan \n a Btech student')

# "Multiline String"
print(''' Hi it\'s me sujan shrestha
i love to do hardwork and i belive in pressure is privilege
now iam working on such environment ''')


print('''Dear sir,
\t\t subject: Asking for job opportunity in your company
Respectfully, 
\t\t I want to request you that currently iam searching for job opportunity
your fathful people
SUJAN SHRESTHA''')


'''

THis is a multiline comment and note that
this sentences will not going to print and
also not showing any error. It work perfectly
'''


# Indexes and Slices

Greeting = 'Hello, Good Morning everyone'
print(Greeting[ : ]) #It will print all the text
print(Greeting[0:6]) #It will print only Hello
print(Greeting[ : : -1])

# The in and not in Operators

Hello = 'This is hello word'
print('This' in Hello )
print('This' is Hello)

name = 'sujan'
my_name = 'sujan'
print(name is my_name)

# F-Strings
print(f'My name is {name}')

# F-String Alternatives: %s and format()

print('My name is %s', %(name) )