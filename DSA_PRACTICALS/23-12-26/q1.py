"""
1. Sort the following data using merge sort algorithm [28, 17, 44, 5, 10, 81, 11]
Merge sort-> Display count of No. of partitions and No. of comparisons 
"""
partition_count=0
comparison_count=0
def merge_sort(a):
    global partition_count,comparison_count
    if len(a)<=1:
        return a
    mid=len(a)//2   #Divide the list in two halves
    partition_count+=1
    left=merge_sort(a[:mid])   #for left half
    right=merge_sort(a[mid:])  #for right half
    result=[]
    i=0
    j=0
    while i<len(left) and j<len(right):
        comparison_count+=1
        if left[i]<right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    #Add remaining elements
    result+=left[i:]
    result+=right[j:]
    return result

a = [28, 17, 44, 5, 10, 81, 11]
print("Original List: ",a)
print("Sorted List: ",merge_sort(a))
print("Number of Partitions: ", partition_count)
print("Number of Comparisons: ",comparison_count)