# def Mygcd(m,n):
#     if(m<n):
#         m,n=n,m
#     while(n):
#         m,n=n,m%n
#     return m
# print(36,24,12,"最大公约数为：",Mygcd(Mygcd(36,24),9))
# for i in range(1,11):
#      print(i,"")
# for i in range(1,11,3):
#      print(i,"")
# print(list(range(5,0,-1)))
# seasons=['Spring','Summer','AUTUMN']
# for i,s in enumerate(seasons,start=1):
#     print("第{0}季节: {1}".format(i,s))
# x=[1,2,3]
# y=[4,5,6]
# zip(x,y)
# print(list(zip(x,y)))
# print(list(map(len,["Spring","summer"])))
# print(list(map(abs,[-1,-2,-3,-4,-5])))
# print(list(map(pow,range(5),range(5))))
# print(list(map(ord,"abcd")))
# print(list(map(lambda x,y:x+y,"abc","de")))
# def one(s):
#     return s==s[::-1]
# def two(s):
#     for i in range(len(s)//2):
#         if s[i]!=s[-i-1]:
#             return False
#         return True
# def three(s):
#     s2=s=list(s)
#     s2.reverse()
#     return s==s2
# def four(s):
#     return "".join(reversed(s))==s
