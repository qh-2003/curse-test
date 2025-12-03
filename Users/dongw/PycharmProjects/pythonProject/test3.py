import pandas as pd

# 创建数据表1 (Enrollments)
enrollments = pd.DataFrame({
    'student_id': [1, 1, 2, 3],
    'course': ['DS', 'ML', 'DS', 'CV']
})

# 创建数据表2 (Grades)
grades = pd.DataFrame({
    'student_id': [1, 1, 2, 3],
    'course': ['DS', 'DS', 'DS', 'NLP'],
    'grade': [85, 90, 88, 92]
})

# 执行左连接（left join）
result = pd.merge(enrollments, grades, on=['student_id', 'course'], how='left')

# 输出结果
print(result)