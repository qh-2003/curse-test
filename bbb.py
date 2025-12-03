import pyhdfs
class HDFSTest2:
    def __init__(self):
        self.client = pyhdfs.HdfsClient(hosts="192.168.13.101,50070",user_name="root")
    def mkdir(self,hdfsPath):
        c=self.client
        c.mkdirs(path=hdfsPath)

    # def test(self):
    #     print(self.client)
# if __name__ == '__main__':
#     h=HDFSTest2()
#     # h.test()
#     h.mkdir("/input/tmp")

    #在HDFS上创建目录，hdfsPath：HDFS目标路径
    #上传数据
    def put(self,local,hdfsPath):
        c=self.client
        c.copy_from_local(localsrc=local,dest=hdfsPath)

    #将本地文件上传到HDFS
    #local 本地路径
    #hdfsPath：HDFS目标路径
    def cat(self,filDir):
        c=self.client
        file=c.open(path=filDir)
        print(file.read().decode("utf8"))

    def get(self,hdfsPath,local):
        c=self.client
        c.copy_to_local(src=hdfsPath,localdest=local)


if __name__=='__main__':
    hdfs=HDFSTest2()
    # hdfs.put("D:\\input\\test.txt","/input/test")
    # hdfs.cat("/input/test")
    hdfs.get("/input/test","D:\\input\\test2.txt")