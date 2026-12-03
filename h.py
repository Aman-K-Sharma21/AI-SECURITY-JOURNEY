# list = [1,2,3,4,4]

# # def has_duplicates(list):
# #     return len(list) != len(set(list))

# # print(has_duplicates)

# # Here is my understanding of this way of doing the solution 

# def has_duplicates(list):
#     seen = set()
#     for num in list:
#         if num in seen:
#             return True
#         seen.add(num)
#     return False
# print(has_duplicates(list))
# # At the beginning of function statement block we declared seen as set using set constructor. Then, we use loop to iterate over the element in the list and inside the statement block of for loop, we check if iterator is present in our set which is our variable seen then return True that means the iterator we iterator is already present in the set and now there is an another same iterator which indicates duplicacy but if the iterator is not in the set then we have to add it to catch further duplicacy of element and return False

# def has_duplicates(list):
#     list.sorted()
#     for i in range(len(list)-1):
#         if list[i] == list[i+1]:
#             return True
#     return False

# def has_duplicates(list):
#     for i in range(len(list)):
#         for j in range(i + 1, len(list)):
#             if list[i] == list[j]:
#                 return True
#     return False 


def solution(list1,target):
    for i in range(len(list1)):
        for j in range(i+1,len(list1)):
            if(list1[i] + list1[j] == target):
                nums = [i,j]
                return nums
list = [5,5]
target = 10
print(solution(list,target))