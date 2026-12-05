#Write a program to check the frequency of a value in a dictionary - {'Codingal' : 2, 'is' : 2, 'best' : 2, 'for' : 2, 'Coding' : 1}.

test_dict = {'Codingal' : 2, 'is' : 2, 'best' : 2, 'for' : 2, 'Coding' : 1}

values_list = []

for key in test_dict:
    values_list.append(test_dict[key])

print("List of values:", values_list)

K = 2
frequency = values_list.count(K)

print("Frequency of", K , "is",frequency)