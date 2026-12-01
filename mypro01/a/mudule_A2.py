import pdfplumber

def get_pdf_creation_time(pdf_path):
    try:
        with pdfplumber.open(pdf_path) as pdf:
            meta = pdf.metadata
            # 获取内置创建时间
            create_date = meta.get("CreationDate")
            modify_date = meta.get("ModDate")
            print("PDF内置创建时间(CreationDate):", create_date)
            print("PDF内置修改时间(ModDate):", modify_date)
            return create_date
    except Exception as e:
        print("读取失败：", e)
        return None

# ========== 修改这里！换成你的PDF路径 ==========
# Windows路径写法示例两种：
# 1. r"E:\test\a.pdf"  （推荐，前面加r，避免转义符问题）
# 2. "E:/test/a.pdf"    （用斜杠/，不用反斜杠）
pdf_file = r"C:\Users\12197\Downloads\14 自动化操作办公软件\资料\Python办公自动化.pdf"
get_pdf_creation_time(pdf_file)
