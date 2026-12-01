# import io
# f = None
# try:
#     f = open("haha.txt", "w", encoding="UTF-8333")
#     f. write("你好,今天你投简历了吗?")
# except BaseException as e:
#     print("--------------------------------")
#     print(e)
# finally:
#     if isinstance(f, io.TextIOWrapper):
#         print("关闭成功")
#         f.close()

# with open("haha.txt", "r+", encoding="utf-8") as f:
#     content = f.readlines()
#     print(content)
#
#     content2 = [line.rstrip() + "#" + str(index) + "\n" for index, line in zip(range(len(content)), content)]
#     print(content2)
#
#     f.writelines(content2)
#     f.seek(0)
#     content = f.readlines()
#     print(content)

import os


# path = r"D:\新建文件夹"
# list_files = os.walk(path,topdown=False)
# for root,dirs,files in list_files:
#     print(root)
#     print(dirs)
#     print(files)
    # for name in files:
    #     print(os.path.join(root,name))
    # for name in dirs:
    #     print(os.path.join(root,name))