ft_list = ["Hello"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "Hello", "tutu!"}
ft_dict = {"Hello" : "titi!"}
#your code here

# -------------------------------------------------------
ft_list.append("World!")
print(ft_list)
# -------------------------------------------------------


# A tuple is a collection which is ordered and unchangeable.
# o create a tuple with only one item, you have to add a comma after the item, otherwise Python will not recognize it as a tuple.
# word = ft_tuple[0]
# tmp = []
# tmp.append(word)
# tmp.append("France!")
# ft_tuple = tuple(tmp)
# print(ft_tuple)

# ft_tuple = (ft_tuple[0], "Morroco!")
# print(ft_tuple)

#Tuple
# tuple_list = list(ft_tuple)
# tuple_list.pop()
# tuple_list.append("Morroco!")
# ft_tuple = tuple(tuple_list)
ft_tuple = ft_tuple[:1] + ("Morroco!",)
print(ft_tuple)
print("check type if tuple ",type(ft_tuple))
# -------------------------------------------------------
# Sets cannot have two items with the same value. (unlike tuple who accept duplicates)
# True and 1 is considered the same value: and are treated as duplicates:


ft_set.remove("tutu!")
ft_set.add("Khouribga!")
print(ft_set)
# -------------------------------------------------------
ft_dict["Hello"] = "1337!"
print(ft_dict)

# $>python Hello.py | cat -e
# ['Hello', 'World!']$
# ('Hello', 'Morroco!')$
# {'Hello', 'Khouribga!'}$
# {'Hello': '1337!'}$
# $>

# to remember
# There are four collection data types in the Python programming language:

# List is a collection which is ordered and changeable. Allows duplicate members.
# Tuple is a collection which is ordered and unchangeable. Allows duplicate members.
# Set is a collection which is unordered, unchangeable*, and unindexed. No duplicate members.
# Dictionary is a collection which is ordered** and changeable. No duplicate members.