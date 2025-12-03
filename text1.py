# # a=18
# # print(id(a))
# # a=25
# # print(id(25))
# # b=25
# # print(id(b))
#
# # x=y=[1,2,3,4]
# # print(id(x))
# # print(id(y))
# # x.append(4)
# # print(x);print(id(x))
# # print(x is y)
# # print(x==y)
# # z=[1,2,3,4,4]
# # print(id(z))
# # print(z is x);print(z==x)
# # a,b=(1,2)
# # print(a);print(b)
# # a,b=b,a
# # # print(a);print(b)
# # class Person:
# #     def sayHello(self):
# #         print("Hello,i am 2204405246qh!")
# # p=Person();
# # p.sayHello()
#
# # from math import sqrt
# # a=1;b=-5;c=6
# # x1=(-b-sqrt(b*b-4*a*c))/(2*a)
# # x2=(-b+sqrt(b*b-4*a*c))/(2*a)
# # print("方程的两个解为：",x1,x2)
# # print(bool(123))
# # a = complex(2, 3)
# # print(a)
# # print(a.real)
# # print(a.imag)
# # print(a.conjugate())
# # import random
# # def gample(stake,trials):
# #     total_belts=0
# #     max_cash=stake
# #     for t in range(trials):
# #         cash=stake
# #         while cash>0:
# #             total_belts+=1
# #             if random.randrange(0,1)==0:
# #                 cash+=1
# #                 max_cash=max(cash,max_cash)
# #             else:
# #                 cash-=1;
# #     print("最大赌资：{}".format(max_cash))
# #     return int(total_belts/trials)
# #
# # print("输掉{}个筹码的平均次数为{}".format(1,gample(1,100)))
# # print("输掉{}个筹码的平均次数为{}".format(5,gample(5,100)))
# # print("输掉{}个筹码的平均次数为{}".format(10,gample(10,100)))
# # print("输掉{}个筹码的平均次数为{}".format(20,gample(20,100)))
# import random  # 导入random模块，用于生成随机数
# # 定义一个函数gample，接收两个参数：stake（赌资）和trials（试验次数）
# def gample(stake, trials):
#     total_belts = 0  # 初始化总筹码数为0，用于记录在整个试验过程中筹码的总变化次数
#     max_cash = stake  # 初始化最大赌资为初始赌资
#     # 使用for循环进行trials次试验
#     for t in range(trials):
#         cash = stake  # 每次试验开始时，将赌资重置为初始赌资
#         # 使用while循环模拟赌博过程，直到赌资为0
#         while cash > 0:
#             total_belts += 1  # 每次赌博，筹码数（或说赌博次数）加1
#             # 使用random.randrange(0, 1)生成一个0或1的随机数，模拟赌博的输赢
#             if random.randrange(0, 1) == 0:
#                 cash += 1  # 赢，赌资加1
#                 max_cash = max(cash, max_cash)  # 更新最大赌资
#             else:
#                 cash -= 1  # 输，赌资减1；注意这里的分号是不必要的，Python中语句末尾不需要分号
#     # 打印出在整个试验过程中出现的最大赌资
#     print("最大赌资：{}".format(max_cash))
#     # 返回平均每次试验输掉所有筹码（即赌资变为0）所需的赌博次数（筹码数除以试验次数）
#     return int(total_belts / trials)
# # 使用gample函数进行四次不同初始赌资的模拟，并打印结果
# print("输掉{}个筹码的平均次数为{}".format(1, gample(1, 100)))
# print("输掉{}个筹码的平均次数为{}".format(5, gample(5, 100)))
# print("输掉{}个筹码的平均次数为{}".format(10, gample(10, 100)))
# print("输掉{}个筹码的平均次数为{}".format(20, gample(20, 100)))
# d={1:'food',2:'food2',3:'food3'}
# print(d.keys())
# print(d.values())
# print(d.items())
# for k in d.keys():print(k,end=" ")
# print("\n")
# for k in d.values():print(k,end=" ")
# print("\n")
# for k in d.items():print(k,end=" ")
# print({1,2,1})
# print({1,'a','True'})
# print({1.2,True})
# print(set())
# print(frozenset())
# print(set('heello'))
# print({'a',[1,2]})
# 6.4
# import datetime
# sName=input('请输入您的姓名：')
# birthyear=int(input('请输入您的出生年份：'))
# age=datetime.date.today().year-birthyear
# print('您好！{0}.您{1}岁。'.format(sName,age))
# import datetime
# sName=input('请输入您的姓名：')
# birthyear=int(input('请输入您的出生年份：'))
# age=datetime.date.today().year-birthyear
# print('您好！{0}.您{1}岁。'.format(sName,age))
# print(1,2,3)
# print(1,2,3,sep="证明")
# print(1,2,3,sep="证明",end="\n")
# for i in range(5):
#     print(i,end=" ")
# class NumberError(Exception):         #自定义异常类，继承于Exception
#     def __init__(self,data):              #构造函数
#         super().__init__(data)        #调用基类构造函数
#         self.data = data              #数据成员
#     def __str__(self):                #重载__str__()方法
#         return self.data + ':            非法数值(< 0)'
# def total(data):                      #数值数据累加和
#     total = 0                         #累加和初值为0
#     for i in data:                    #循环迭代每个数据
#         if i < 0: raise NumberError(str(i)) #负数则抛出异常
#         total += i                    #否则，累加非负数数值数据
#     return total                      #返回非负数数据的累加和
# #测试代码
# data1 = (44, 78, 90, 80, 55)          #创建元组数据
# print('总计=', total(data1))               #元组数据汇总
# data2 = (44, 78, 90, -80, 55)            #创建元组数据
# print('总计=', total(data2))               #元组数据汇总
# def area(r: float) -> float:
#     res: float = r * r*3.14
#     return res
# r1=1.2
# print(area(r1))
import logging
import math
import random
import string

# str1=input("请输入表达式：")
# eval(str1)
# exec("for i in range(1,11):print(i)")
# def big(a,b):
#     return a>b
# print(list(map(big,[111,222,333,444,555],[666,777,888,999])))

# import copy
# one=['1',['2','3']]
# two=one[:]
# three=list(one)
# four=copy.copy(one)
# print(id(one))
# print(id(two))
# print(id(three))
# print(id(four))
# two[0]='2'
# two[1][1]='4'
# print(one)
# print(two)
# y=int(input("请输入年份"))
# import calendar
# if(calendar.isleap(y)):
#     print("闰年")
# else:
#     print("不是闰年")
# sumo=0;sumj=0
# for i in range(1,101):
#     if(i%2==0):
#         sumo+=i
#     elif(i%2!=0):
#         sumj+=i
# print(f"1到100的偶数和是{sumo}")
# print(f"1到100的奇数和是{sumj}")
# n=1;e=1;t=1
# while(1/t>=pow(10,-6)):
#     t*=n
#     e+=1/t
#     n+=1
# print(e)

# for i in range(1,10):
#     s=""
#     for j in range(1,10):
#         if(i>j):
#             s+=str.format("{0:1}*{1:1}={2:<2} ",j,i,i*j)
#     print(s)
# season=['Spring','Summer','Autumn','Winter']
# for i in enumerate(season,start=1):
#     print("第{0}季节：".format(i,j))
# print(complex(1,1))
# print(1+3j.real)
# print(1+3j.imag)
# print(1+3j.conjugate())
# print(bool())
# import random
# def gamble(stake,trials):
#     total_belt=0
#     max_cash=stake
#     for t in range(trials):
#         cash=stake
#         while cash>0:
#             total_belt+=1
#             if random.randrange(0,2)==0:
#                 cash+=1
#                 max_cash=max(max_cash,cash)
#             else:
#                 cash-=1
#     return total_belt/trials
# if __name__=="__main__":
#     print("输掉{}个筹码的平均次数是{}".format(1,gamble(1,100)))
# import random
# def gamble(stake,trials):
#     cash=stake
#     totalbet=0
#     maxcash=cash
#     for t in range(trials):
#         cash=stake
#         while cash>0:
#             totalbet += 1
#             if(random.randrange(0,2)==0):
#                 cash+=1
#                 maxcash = max(maxcash, cash)
#             else:
#                 cash-=1
#
#     return totalbet/trials
# if __name__=="__main__":
#     print("筹码输到为零所需的平均下注次数为：{}".format(gamble(1,100)))

# s1=b"hello world"
# s2="覃浩"
# print(s1.decode('utf-8'))
# print(s2.encode("utf-8"))
# t=[1,2,3,4,5]
# print(t[:3])
# a=[1,2,3,4,5,6,7,8,9]
# a.append(10)
# b=[11,12,13,14,15,16,17]
# a.extend(b)
# print(a)
# a.clear()
# a.extend(b)
# a.pop(1)
# a.insert(1,12)
# print(a)
# intN=123456
# total=0
# for i in (str(intN)):
#     total=total+int(i)
# print(total)
# print("1".center(30))
# print(format("121","^30"))
# print(format("12321","^30"))
# print("1".rjust(10," "))
# print(format("121",">10"))
# print(format("12321",">10"))
# print("1".rjust(30,"*"))
# print(format("121","*>30"))
# print(format("12321","*>30"))
# fil_name="text2.py"
# wordcount=0
# cword=0
# linecount=0
# with open("text1.py","r",encoding="utf-8")as f:
#     for line in f:
#         linecount+=1
#         word=line.split()
#         wordcount+=len(word)
#         cword+=len(line)
# print("行数",linecount)
# print("单词数",wordcount)
# print("字母数量",cword)
# d={1:"奥拉星",2:"元神",3:"无畏契约"}
# print(d.keys())
# for k in d.keys():
#     print(k,end=" ")
# print(d.values())
# for j in d.values():
#     print(j,end=" ")
# print(d.items())
# for item in d.items():
#     print(item,end=" ")
# cwords=0;numcount=0;spacecount=0
# s=str(input("请输入字符串"))
# for i in s:
#     if i.isalpha():
#         cwords+=1
#     elif i.isdigit():
#         numcount+=1
#     elif i.isspace():
#         spacecount+=1
# print("字母数：",cwords)
# print("数字数:",numcount)
# print("空格数:",spacecount)
# s=str(input("请输入字符串"))
# words=s.split()
# wordscount=len(words)
# print(wordscount)
# def clcl(s):
#     l=[]
#     for i in s:
#         if i not in l:
#             l.append(i)
#     print(l)
# s=[1,1,1,1,2,2,2,3,34,4,5,235,2.525,2]
# clcl(s)
# def one(s):
#     return s==s[::-1]
# def two(s):
#     for i in range(len(s)//2):
#         if(s[i]!=s[-i-1]):
#             return False
#     return True
# def three(s):
#     slist=list(s)
#     slist2=slist
#     slist.reverse()
#     return slist==slist2
# def four(s):
#     return ''.join(reversed(s))==s
# def five(s):
#     if(len(s)==0):
#         return True
#     elif(len(s)==1):
#         return True
#
#     return s[0]==s[-1] and five(s[1:-1])
# s="12321"
# print(one(s))
# print(two(s))
# print(three(s))
# print(four(s))
# print(five(s))
# import argparse
# parser=argparse.ArgumentParser()
# parser.add_argument("--length",default=10,type=int,help="the length of the")
# parser.add_argument("--width",default=10,type=int,help="the width of the")
# args=parser.parse_args()
# area=args.length*args.width
# print(area)
# import datetime
# name=str(input("Enter your name : "))
# year=int(input("Enter your year : "))
# age=datetime.date.today().year-year
# print(age)
# a=[]
# x=float(input("请输入一个实数"))
# while x!=-1:
#     a.append(x)
#     x=float(input("请输入一个实数，输入-1终止"))
# print(len(a))
#
# print(str.format("总和{0:.2f}",sum(a)))
#
# print(str.format("平均值{0:.2f}",sum(a)/len(a)))

# import getpass
# username=str(input("用户名："))
# passwd=getpass.getpass("密码：")
# if(username=="qh" and passwd=="password"):
#     print("Login")
# else:
#     print("Wrong")

# import sys
# filename = sys.argv[0]
# f=open(filename,"r",encoding="utf-8")
# lineno=0
# while True:
#     lineno+=1
#     line=f.readline()
#     if line:
#         print(lineno,":",line)
#     else:
#         break
# f.close()

# import sys
# filename=sys.argv[0]
# lineno=0
# with open(filename,"r",encoding="utf-8")as f:
#     for line in f:
#         lineno+=1
#         print(lineno,":",line)

# with open(filename,"w",encoding="utf-8")as f:
#     f.write("Hello\nworld")
#     f.writelines("today is aolaxing\n更新")
# import csv
# def(csvfilepath):
#     with open(csvfilepath,newline='') as f:
#         f_csv=csv.reader(f)
#         header=next(f_csv)
#         for row in f_csv:
#             print(row)


# try:
#     f=open("text.txt","w")
#     while True:
#         s=input("请输入字符串，q或Q结束")
#         if s.upper()=="Q":
#             break
#         f.write(s+"\n")
# except KeyboardInterrupt:
#     print("程序中断")
# finally:
#     f.close()
# class NumberError(Exception):
#     def __init__(self,data):
#         super().__init__(data)
#         self.data = data
#     def __str__(self):
#         return self.data+":非法数值（<0）"
# def total(data):
#     total=0
#     for i in data:
#         if i<0: raise NumberError(str(i))
#         total+=i
#     return total
# data=[1,2,3,4,5,6]
# print(total(data))
# logger=logging.getLogger('log_test')
# logger.setLevel(logging.debug())
# fh=logging.FileHandler("log_test.log")
# fh.setLevel(logging.DEBUG)
# ch=logging.StreamHandler()
# ch.setLevel(logging.error())
# formatter=logging.Formatter('')
# fh.setFormatter(formatter)
# ch.setFormatter(formatter)
# def prstart(n):
#     print(("*"*n).center(40))
# import sys
# lines=int(sys.argv[1])
# for i in range(1,2*lines,2):
#     prstart(i)
import sys
# def harmon(n):
#     total=0.0
#     for i in range(1,n+1):
#         total+=1.0/i
# f=lambda:x,y:x+y
# type(f)
# f(11,22)
# def exchange(a,i,j):
#     a[i],a[j]=a[j],a[i]
# def shuffle(a):
#     n=len(a)
#     for i in range(n):
#         r=random.randrange(i,n)
#         exchange(a,i,r)
#
# a=[1,2,3,4,5,6,7,8,9]
# shuffle(a)
# print(a)
# def my_sum(mid,end,midrate=0.4):
#     score=mid*midrate+end*(1-midrate)
#     return score
# print(my_sum(90,60,midrate=0.4))
# def my_sum3(a,b,*c):
#     total=a+b
#     for i in c:
#         total+=int(i)
#     return total
# print(my_sum3(1,2,3,4,5,6,7,8,9,10))
# print(my_sum3(1,2,3,4,5,6,7,8,9))

# def my_sum4(a,b,*c,**d):
#     total=a+b
#     for i in c:
#         total+=int(i)
#     for key in d:
#         total+=d[key]
#     return total
# print(my_sum4(1,2,3,4,5,6,7,8,male=6,female=7))
# def areaa(r:float)->float:
#     res:float=3.14*r*r
#     return res
# def my_maxn(a,b,*c):
#     maxvalue=a
#     if(b>a):
#         maxvalue=b
#     for i in c:
#         if i >maxvalue:
#             maxvalue=i
#     return maxvalue
# print(my_maxn(1,2,3,4,5,6,7,8))
# import math
# def isprime(n):
#     for i in range(2,int(math.sqrt(n))+2):
#         if(n%i==0):
#             return False
#     return True
# print(isprime(2))
# def is_prime(n):
# #     if n<2:
# #         return False
# #     i=2
# #     while i*i<=n:
# #         if(i%n==0):
# #             return False
# #         i+=1
# #     return True
# # print(is_prime(1))
# class Person1():
#     def __init__(self,name):
#         self.__name =name
#     @property
#     def name(self):
#         return self.__name
# class Person2():
#     def __init__(self,name):
#         self.__name=name
#     @property
#     def name(self):
#         return self.__name
#     @name.setter
#     def name(self,value):
#         self.__name=value
#     @name.deleter
#     def name(self):
#         del self.__name
# p=Person2("qh")
# print(p.name)
# p.name=input("请输入要更改的姓名")
# print(p.name)
# class Person3():
#     def __init__(self,name):
#         self.__name=name
#     def getname(self):
#         return self.__name
#     def setname(self,value):
#         self.__name=value
#     def delname(self):
#         del self.__name
#     name=property(getname,setname,delname,"I'm the 'name'property")
# p=Person3("aolaxing")
# print(p.name)
# p.name="aolaxingxing"
# print(p.name)
# class FOO:
#     classname='foo'
#     def __init__(self,name):
#         self.name=name
#     def f1(self):
#         print(self.name)
#     @staticmethod
#     def f2():
#         print("static")
#     @classmethod
#     def f3(cls):
#         print(cls.classname)
# f=FOO("傻逼")
# f.f1()
# FOO.f2()
# FOO.f3()
# class person21():
#     def sayhi(self,name=None):
#         self.name = name
#         if(name==None):
#             print("您好")
#         else:
#             print("您好",self.name)
# p=person21()
# p.sayhi("fuckyou")
# import math
# class Dimension():
#     def __init__(self,x,y):
#         self.x=x
#         self.y=y
#     def area(self):
#         pass
# class  Circle(Dimension):
#     def __init__(self,r):
#         super().__init__(r,0)
#     def area(self):
#         return math.pi*self.x*self.x
# class Rectangle(Dimension):
#     def __init__(self,w,h):
#         super().__init__(w,h)
#     def area(self): return self.x*self.y
# d1=Circle(2)
# d2=Rectangle(2,2)
# print(d1.area())
# print(d2.area())
# class Person():
#     def __init__(self,name,slef):
#         self.name=name

# import copy
# a1=["qh",["qh2",2]]
# a2=a1[:]
# a3=list(a1)
# a4=copy.copy(a1)
#
# a2[0]="qqhh"
# print(id(a1[0]))
# print(id(a2[0]))
# print(id(a1[1]))
# print(id(a2[1]))
# print(a1)
# print(a2)
# print()
# import copy
# a1=["qh",["qh2",1]]
# a2=copy.deepcopy(a1)
# print(id(a1))
# print(id(a2))
# print(id(a2[1]))
# print(id(a1[1]))
# a2[1][1]=2
# print(id(a2[1]))
# print(id(a1[1]))
# print(a1)
# print(a2)
# a=["奥","拉","星","高","手"]
# f=iter(a)
# while True:
#     try:
#         i=next(f)
#     except StopIteration:
#         break
#
#     print(i,end=" ")
# def fib():
#     a,b=0,1
#     while True:
#         a,b=b,a+b
#         yield a
# if __name__=="__main__":
#     fibs=fib()
#     for f in fibs:
#          if f<1000:
#              print(f,end=" ")
# def GCD(m,n):
#     if m<n:
#         m,n=n,m
#     while(n!=0):
#         m,n=n,m%n
#     return  m
# import math
# x=int(input("请输入x"))
# if(x>=0):
#     y=math.sin(x)+2*math.sqrt(x+math.exp(4))-pow(x+1,3)
# else:
#     y=math.log(-5*x)-(math.fabs  (x*x-8*x))/7*x+math.e
# sumo=0
# sumj=0
# for i in range(1,101):
#     if i%2==0:
#         sumo+=i
#     else:
#         sumj+=i
# print("偶数和",sumo)
# print("奇数和",sumj)
# i=1;sumo=0;sumj=0;sum=0
# while i<=100:
#     sum+=i
#     if(i%2==0):
#         sumo+=i
#     else:
#         sumj+=i
#     i+=1
# print("奇数{0}偶数{1}全{2}".format(sumj,sumo,sum))
# import math
# e=1;n=1;i=1
# while (1/n)>=math.pow(10,-6):
#     n*=i
#     e+=1/n
#     i+=1
# print(e)
# for i in range(1,10):
#     s=""
#     for j in range(1,10):
#         if(i>=j):
#             s+=str.format("{0:1}*{1:1}={2:<2} ",i,j,i*j)
#     print(s)
# for i in range(1,10):
#     s=""
#     si=" "
#     for j in range(1,10):
#         if i>j:
#             s+=str.format("{0:7}",si)
#         else:
#             s+=str.format("{0:1}*{1:1}={2:<2} ",i,j,i*j)
#     print(s)
# import json
# urls={"http://127.0.0.1:","www.baidu.com","http://127.0.0.2:","http://127.0.0.3:","http://127.0.0.4:"}
# with open(r"text.txt","r",encoding="utf-8") as f:
#     urls=json.loads(f)
#     print(urls)
# import logging
# logger=logging.getLogger(__name__)
# logger.setLevel()
# fh=logger.FileHandler()
# fh.setLevel(logging.DEBUG)
# """简易通信录程序"""
# import os, json                            #导入模块
# ab = {}                                    #通信录保存在字典中
# #从JSON文件中读取通信录
# if os.path.exists("addressbook.json"):
#     with open(r'addressbook.json', 'r', encoding='utf-8') as f: #打开文件（读取模式）
#         #从文件中读取JSON字符串并反序列化后返回该对象
#         ab = json.load(f)
# while True:                             #一直循环直至键入0
#     print("|---欢迎使用通讯录程序---|")
#     print("|---1：显示通讯录清单 ---|")
#     print("|---2：查询联系人资料 ---|")
#     print("|---3：插入新的联系人 ---|")
#     print("|---4：删除已有联系人 ---|")
#     print("|---0：退出 -------------|")
#     choice = input('请选择功能菜单(0-4):')
#     if choice == '1':                        #显示通讯录清单
#         if(len(ab)==0):
#             print("通讯录为空")
#         else:
#             for k, v in ab.items():
#                 print("姓名={},联系电话={}".format(k, v))
#     elif choice == '2':                       #查询联系人资料
#         name = input("请输入联系人姓名：")
#         if(name not in ab):
#             ask = input("联系人不存在，是否增加用户资料(Y/N)")
#             if ask in ["Y", "y"]:
#                 tel = input("请输入用户联系电话：")
#                 ab[name] = tel
#         else:
#             print("联系人信息：{} {}".format(name, ab[name]))
#     elif choice == '3':                       #插入新的联系人
#         name=input("请输入联系人姓名：")
#         if(name in ab):
#             print("已存在联系人：{} {}".format(name, ab[name]))
#             ask = input("是否修改用户资料(Y/N)")
#             if ask in ["Y", "y"]:
#                 tel = input("请输入用户联系电话：")
#                 dict[name] = tel
#         else:
#             tel = input("请输入用户联系电话：")
#             ab[name] = tel
#     elif choice == '4':                       #删除已有联系人
#         name = input("请输入联系人姓名：")
#         if(name not in ab):
#             print("联系人不存在：{}".format(name))
#         else:
#             tel = ab.pop(name)
#             print("删除联系人：{} {}".format(name, tel))
#     elif choice == '0':                       #保存到JSON文件并退出循环
#         with open(r'addressbook.json', 'w', encoding='utf-8') as f:
#             json.dump(ab, f)
#         break

import math
m=int(input("请输入一个整数(>1"))
k=int(math.sqrt(m))
flag=True
i=2
while i<=k and flag==True:
    if m%i==0:
        flag=False
    else:
        i+=1
if flag==True:





