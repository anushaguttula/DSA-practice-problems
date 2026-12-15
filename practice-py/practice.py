# day 1
# def lcm(a,b):
#     n=max(a,b)
#     while (n<=a*b):
#         if(n%a==0 and n%b==0):
#             return n
#         n=n+1
# print(lcm(8,6))


# def gcd(a,b):
#     n=min(a,b)
#     while n>=0:
#         if(a%n==0 and b%n==0):
#             return n
#         n=n-1
# print(gcd(6,8))


# def dec_to_bin(a):
#     s=""
#     while a>0:
#         remainder=a%2
#         s=str(remainder)+s
#         a=a//2
#     return s
# print(dec_to_bin(24))


# def bin_to_dec(a):
#     n=len(a)
#     i=0
#     dec=0
#     while i<n:
#         digit=int(a[i])
#         dec=dec+digit*2**(n-i-1)
#         i+=1
#     return dec
# print(bin_to_dec("0101"))

# ----day2----
#------pascal pattern
# n=6
# arr=[1]
# print(arr)
# i=2
# while(i<=n):
#     arr.append(1)
#     row=[1]
#     j=1
#     while(j<i-1):
#         row.append(arr[j]+arr[j-1])
#         j+=1
#     row.append(1)    
#     arr=row     
#     print(arr)
#     i+=1


# find 2nd largest element in the array

# def second_lar(arr):
#     large=arr[0]
#     small=[]
#     i=0
#     while(i<len(arr)):
#         if(arr[i]>large):
#             large=arr[i]
#         i+=1
#     i=0
#     while(i<len(arr)):
#         if(arr[i]<large):    
#            small.append(arr[i]) 
#         i+=1
#     return max(small)
# arr=[10,30,15,20,5]
# print(second_lar(arr))

# ----- day3-----

# Remove duplicates

# def remove_dup(arr):
#      row=[]
#      i=0
#      while(i<len(arr)):
#          if(arr[i] not in row):
#              row.append(arr[i])
#          i+=1
#      return row          
# arr=[1,3,7,9,3,2,9,6]
# print(remove_dup(arr))

# k-rotation

# def rotation(arr,k):
#     n=len(arr)
#     last=[]
#     i=n-k
#     while(i<n):
#         last.append(arr[i])
#         i+=1
#     i=0
#     while(i<n-k):
#         last.append(arr[i])
#         i+=1    
#     return last 

# arr=[1,2,3,4,5]
# print(rotation(arr,2))


# ---day-4----
# find the largest substring without duplicates.
def gen_sub_str(s):
    n=len(s)
    i=0
    while(i<n):
        ss= ""
        j=i
        while(j<n):
            ss +=s[j]
            print(ss)
            j +=1
        i +=1
gen_sub_str("dog")

# palindrome two-pointer
def palindrome(p):
    n=len(str)
    i=0
    j=n-1
    while(i<j):
        if(p[i]!=p[j]):
            return False
        return p
print(palindrome("madam"))
