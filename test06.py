#!user/bin/python3
# coding utf-8
from mrjob.job import MRJob
class Wordcount(MRJob):
    def mapper(self,key,value):
        s=str(value)
        q=s.split("\t")
        if q[4]=="-":
            score=q[4].replace("-",0)
            yield None,(q[0],q[1],q[2],score,q[4])
        else:
            yield None,(q[0],q[1],q[2],q[4],q[5])
    def reducer(self,key,values):
        yield key,sum(values)
if __name__ == '__main__':
    Wordcount.run()