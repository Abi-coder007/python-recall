# previous = 0
# current = 1
# result = 0
#
# user_input = int(input("Enter a number: "))
#
# for i in range(user_input):
#     print(previous)
#     result = previous + current
#     previous = current
#     current = result
#
'''
Enter a number: 5
0
1
1
2
3
'''



num = 0
rangee = 1
result =0

user = int(input("enter a number: "))

for i in range(user):
    print(num)
    result += num
    num = num + 1

'''
o/p
0
1
2
3
4
'''
