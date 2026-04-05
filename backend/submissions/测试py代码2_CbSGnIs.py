# 计算1至100的累加和
sum_result = 0
for num in range(1, 101):
    sum_result = sum_result + num
print("1到100的累加和是：", sum_result)

# 生成10以内的偶数列表
even_nums = []
for i in range(10):
    if i % 2 == 0:
        even_nums.append(i)
print("10以内的偶数列表：", even_nums)