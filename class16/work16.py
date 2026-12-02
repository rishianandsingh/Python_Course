# ! SORTING
#? SELECTION SORT
# n = int(input())
# arr = list(map(int, input().split()))
# i = 0
# while i < n-1:
#     j = i+1
#     least = i
#     while j < n:
#         if arr[j] < arr[least]:
#             least = j
#         j += 1
#     arr[i], arr[least] = arr[least], arr[i]
#     i += 1

# print(arr)

#? INSERTION SORT
#* SIR
# def insertion_sort(a):
#     n = len(a)
#     i = 1
#     while i < n:
#         key = a[i]
#         j = i-1
#         while j >= 0 and a[j] > key:
#             a[j+1] = a[j]
#             j -= 1
#         a[j+1] = key
#         i += 1
#     print(a)


#* SELF
# n = int(input())
# arr = list(map(int, input().split()))
# for i in range(n):
#     key = arr[i]


