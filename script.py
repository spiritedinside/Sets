# ============================================
# Creating Sets
# ============================================

# Method 1: Using curly braces {}
fruits = {'apple', 'banana', 'cherry'}
print(fruits)  # {'cherry', 'banana', 'apple'} - order may vary!

# Method 2: Using set() constructor
numbers = set([1, 2, 3, 2, 1])  # From a list
print(numbers)  # {1, 2, 3} - duplicates removed!

# Converting string to set (each character becomes an element)
letters = set('hello')
print(letters)  # {'h', 'e', 'l', 'o'} - only one 'l'!

# Creating an empty set
empty_dict = {}        # This is a DICTIONARY!
empty_set = set()      # This is a SET!

print(type(empty_dict))  # <class 'dict'>
print(type(empty_set))   # <class 'set'>

# Create a set called my_hobbies with at least 3 hobbies.
# Then try adding a duplicate - what happens?

hobbies = {'gaming', 'music', 'math', 'anime'}
print(hobbies)

# Demonstrating set characteristics
my_set = {3, 1, 4, 1, 5, 9, 2, 6}
print(my_set)  # {1, 2, 3, 4, 5, 6, 9} - sorted? No! Just happens to look that way

# Cannot index into a set
# print(my_set[0])  # TypeError: 'set' object is not subscriptable

# But you CAN iterate through a set
for num in my_set:
    print(num, end=' ')  # Prints each number (order not guaranteed)

# Fast membership testing - this is where sets SHINE!
print(5 in my_set)   # True - checked instantly!
print(10 in my_set)  # False

# ============================================
# Adding Elements
# ============================================
colors = {'red', 'blue'}

# add() - Add a single element
colors.add('green')
print(colors)  # {'red', 'blue', 'green'}

# Adding a duplicate does nothing (no error!)
colors.add('red')
print(colors)  # {'red', 'blue', 'green'} - still only one 'red'

# update() - Add multiple elements from any iterable
colors.update(['yellow', 'purple'])
print(colors)  # {'red', 'blue', 'green', 'yellow', 'purple'}

# You can even update from a string (each char is added)
letters = set()
letters.update('abc')
print(letters)  # {'a', 'b', 'c'}

# ============================================
# Removing Elements
# ============================================
fruits = {'apple', 'banana', 'cherry', 'date'}

# remove() - Remove an element (raises KeyError if not found!)
fruits.remove('banana')
print(fruits)  # {'apple', 'cherry', 'date'}

# fruits.remove('mango')  # KeyError: 'mango'

# discard() - Remove an element (NO error if not found - safer!)
fruits.discard('cherry')  # Removes cherry
fruits.discard('mango')   # Does nothing, no error!
print(fruits)  # {'apple', 'date'}

# pop() - Remove and return an ARBITRARY element
removed = fruits.pop()
print(f"Removed: {removed}")  # Could be 'apple' or 'date'!

# clear() - Remove ALL elements
fruits.clear()
print(fruits)  # set()

# ✏️ Try It Yourself!
#
# Create a set of 5 numbers. Practice using add(), remove(), and discard().
# What happens when you try to remove something that isn't there?

nums = {1, 3, 5, 7, 9}
nums.add(11)
nums.remove(7)
nums.discard(3)

# Let's work with two sets
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

# ============================================
# UNION (|) - All elements from BOTH sets
# ============================================
print(A | B)            # {1, 2, 3, 4, 5, 6}
print(A.union(B))       # {1, 2, 3, 4, 5, 6}

# ============================================
# INTERSECTION (&) - Only elements in BOTH sets
# ============================================
print(A & B)            # {3, 4}
print(A.intersection(B)) # {3, 4}

# ============================================
# DIFFERENCE (-) - Elements in A but NOT in B
# ============================================
print(A - B)            # {1, 2}
print(A.difference(B))   # {1, 2}
print(B - A)            # {5, 6} - Order matters!

# ============================================
# SYMMETRIC DIFFERENCE (^) - Elements in A OR B, but NOT both
# ============================================
print(A ^ B)            # {1, 2, 5, 6}
print(A.symmetric_difference(B))  # {1, 2, 5, 6}

# Method advantage: Works with any iterable!
my_set = {1, 2, 3}
my_list = [3, 4, 5]

print(my_set.union(my_list))  # {1, 2, 3, 4, 5} - Works!
# print(my_set | my_list)  # TypeError! Can't use | with a list