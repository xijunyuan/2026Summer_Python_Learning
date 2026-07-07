print("--------测试开始--------")

# ----------------------------------------------------
# 方式1：import 包.模块
print("\n--- 1. import PeopleAndCalculation.ShapeCalculate ---")
import PeopleAndCalculation.ShapeCalculate as scl
print("调用 circle_area(3)：", scl.circle_area(3))

# ----------------------------------------------------
# 方式2：from ... import ...
print("\n--- 2. from PeopleAndCalculation import People, Professor ---")
from PeopleAndCalculation.TstinghuaPeople import People
stu = People("002", "李四", "lisi@mail.com")
print("创建 People 对象成功：", stu.name)

# ----------------------------------------------------
# 方式3：from ... import ... as ...
print("\n--- 3. from my_package.geometry import circle_perimeter as cp ---")
from PeopleAndCalculation.ShapeCalculate import circle_perimeter as cp
print("调用 circle_perimeter(4)：", cp(4))

print("\n=== 测试结束 ===")