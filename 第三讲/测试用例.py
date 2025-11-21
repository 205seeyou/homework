# 测试用例1：正数天数增量
def test_relativedelta_days():
    dt = datetime(2025, 11, 20)
    assert dt + relativedelta(days=5) == datetime(2025, 11, 25)

# 测试用例2：正数月份增量（跨月场景）
def test_relativedelta_months():
    dt = datetime(2025, 11, 20)
    assert dt + relativedelta(months=3) == datetime(2026, 2, 20)

# 测试用例3：负数天数增量
def test_relativedelta_negative():
    dt = datetime(2025, 11, 20)
    assert dt + relativedelta(days=-2) == datetime(2025, 11, 18)