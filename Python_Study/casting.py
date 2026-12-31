#자료형 변환 type casting

a = "10"
print("a 타입:",type(a))

converted_a = int(a)
print("converted_a 타입:", type(converted_a))

print(10+converted_a)

b = 5.8
print(type(b))
print(type(int(b)))
b_1 = int(b)
print(b_1)

c = "3.14"
print(float(c) + 1)

d = 10
print(float(d))

age = 25
print("내 나이는 " + str(age) + "살 입니다.") # 숫자형 문자는 숫자형 타입으로 상호 캐스팅 가능하다.

# 에러가 나는 사례들:
# print(int("안녕"))
# print(int("3.14"))