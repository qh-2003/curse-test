#!user/bin/python3
# coding utf-8
from mrjob import MRjob
class Wordcount(MRjob):
    def mapper(self,key,value):
        words=str(value).split(" ")pyth
        for word in words:
            yield word,1
    def reducer(self,key,values):
        yield key,sum(values)
