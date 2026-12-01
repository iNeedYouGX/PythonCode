"""
本模块用于计算公司员工的薪资
"""
company = "北京尚学堂"

def yearSalary(monthSalary):
    """根据传入的月薪，计算出年薪"""
    return monthSalary * 12

def daySalary(monthSalary):
    """根据传入的月薪，计算出每天的薪资"""
    return  monthSalary/22.5

if __name__ == '__main__':
   print( daySalary(1))