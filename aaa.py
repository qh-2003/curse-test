from hdfs import Client

# class HDFSTest():
#     def __init__(self):
#         # 修正 URL 格式，移除多余的冒号
#         self.client = Client(url="http://192.168.13.101:50070")
#         print("返回操作 HDFS 的对象：", self.client)
#
# if __name__ == "__main__":
#     hdfs_test = HDFSTest()


# class HDFSTest():
#     def __init__(self):
#         # 添加user参数，指定HDFS用户名
#         self.client = Client(url="http://192.168.13.101:50070")
#
#     def status(self):
#         c = self.client
#         print(c.status(hdfs_path="/input", strict=False))
#
# if __name__ == "__main__":
#     h=HDFSTest()
#     h.status()

class HDFSTest():
    def __init__(self):
        self.client=Client(url="http://192.168.13.101:50070")
    def content(self):
        c=self.client
        print(c.content(hdfs_path="/",strict=False))
        print(c.content(hdfs_path="/input", strict=False))
        print(c.content(hdfs_path="/output", strict=False))
if __name__=="__main__":
    h=HDFSTest()
    h.content()