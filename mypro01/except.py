from sys import prefix

# try:
#     a = input("请输入被除数：")
#     b = input("请输入除数：")
#     c = float(a)/float(b)
#     print(c)
# except ZeroDivisionError:
#     print("异常：除数不能为0")
# except TypeError:
#     print("异常：除数和被除数都应该为数值类型")
# except BaseException as e:
#     print(e)
#     print(type(e))
# finally:
#     print("我是finally, 最后都要走这里")



# try:
#     f = open("C:/Users/12197/Downloads/haha.txt", "r", encoding="utf-8")
#     content = f.readlines()
#     print(content)
# except BaseException as e:
#     print(e)
#
# finally:
#     f.close()
#     print("文件关闭了")


# with open("C:/Users/12197/Downloads/haha.txt", "r", encoding="utf-8") as f:
#     for line in f:
#         print(line)


import traceback

try:
    print("steps")
    num = 1/1
except :
    print("error")
    print(traceback.format_exc())
    with open("C:/Users/12197/Downloads/haha.txt", "a") as f:
        traceback.print_exc(file=f)

print("done")

class AgeError(Exception):
    def __init__(self, errorAge):
        Exception.__init__(self)
        print("---------------errorAge")
        self.errorAge = errorAge
        self.errorAge = errorAge

    def __str__(self):
        print("---------------errorAge-----------------")
        print("年龄错误:{0}".format(self.errorAge))
        return str(self.errorAge)+"年龄错误"

a = int(input("请输入年龄"))
if a > 0 and a < 100:
    print(a)
else:
    raise AgeError(a)




