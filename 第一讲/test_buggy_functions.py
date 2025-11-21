"""
测试用例文件
测试 buggy_functions.py 中的三个函数
至少包含6个测试用例，覆盖正常和异常情况
"""

import pytest
from buggy_functions import divide, find_max, get_item


class TestDivide:
    """测试除法函数"""
    
    def test_divide_normal(self):
        """测试用例1: 正常除法"""
        assert divide(10, 2) == 5
        assert divide(9, 3) == 3
    
    def test_divide_by_zero(self):
        """测试用例2: 除数为0的异常情况（缺陷1）"""
        with pytest.raises(ZeroDivisionError):
            divide(10, 0)


class TestFindMax:
    """测试查找最大值函数"""
    
    def test_find_max_positive(self):
        """测试用例3: 正数列表"""
        assert find_max([1, 5, 3, 9, 2]) == 9
        assert find_max([10, 20, 15]) == 20
    
    def test_find_max_negative(self):
        """测试用例4: 负数列表（缺陷2）"""
        assert find_max([-5, -2, -10, -1]) == -1
    
    def test_find_max_mixed(self):
        """测试用例5: 混合正负数"""
        assert find_max([-5, 3, -2, 8, 0]) == 8


class TestGetItem:
    """测试获取列表元素函数"""
    
    def test_get_item_valid_index(self):
        """测试用例6: 有效索引"""
        lst = [10, 20, 30, 40]
        assert get_item(lst, 0) == 10
        assert get_item(lst, 2) == 30
    
    def test_get_item_out_of_bounds(self):
        """测试用例7: 索引越界（缺陷3）"""
        lst = [10, 20, 30]
        with pytest.raises(IndexError):
            get_item(lst, 10)
    
    def test_get_item_negative_index(self):
        """测试用例8: 负索引（Python支持负索引）"""
        lst = [10, 20, 30]
        assert get_item(lst, -1) == 30
