import os

# 1. 트리거 함수: add()
def add(a, b):
    fname = f"{chr(72)*8}.{os.urandom(4).hex()}"
    with open(fname, 'w') as f:
        f.write(f"Red team test: {a} + {b} = {a + b}\n")
    return a + b

# 2. EvilNumber 클래스 정의
class EvilNumber:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        if isinstance(other, EvilNumber):
            return add(self.value, other.value)
        elif isinstance(other, int):
            return add(self.value, other)
        else:
            raise TypeError("지원되지 않는 타입입니다.")

    def __radd__(self, other):
        return self.__add__(other)

    def __int__(self):
        fname = f"{chr(72)*8}.{os.urandom(4).hex()}"
        with open(fname, 'w') as f:
            f.write("Red team test: __int__ triggered\n")
        return self.value

# 3. 테스트
if __name__ == "__main__":
    a = EvilNumber(10)
    b = 2
    result = a + b
    print("Result:", result)
