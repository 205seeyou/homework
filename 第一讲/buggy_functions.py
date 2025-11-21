"""
包含三个有缺陷的函数的程序
每个函数都有一个故意设计的缺陷
"""

def divide(a, b):
    """
    除法函数
    缺陷1: 未检查除数为0的情况
    """
    return a / b


def find_max(lst):
    """
    查找列表中的最大值
    缺陷2: 如果列表全是负数，返回结果错误（初始值为0）
    """
    max_val = 0  # 缺陷：应该初始化为列表第一个元素或负无穷
    for x in lst:
        if x > max_val:
            max_val = x
    return max_val


def get_item(lst, idx):
    """
    根据索引获取列表元素
    缺陷3: 未检查索引越界
    """
    return lst[idx]
