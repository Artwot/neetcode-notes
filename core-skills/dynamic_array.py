class DynamicArray:
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("Capacity of the array must be greater than 0")
        self.capacity = capacity
        self.length = 0
        self.arr = [0] * capacity

    def get(self, i: int) -> int:
        if i < self.length:
            return self.arr[i]
        raise IndexError("Index out of range")

    def set(self, i: int, n: int) -> None:
        pass

    def pushback(self, n: int) -> None:
        last_index = self.length
        self.arr[last_index] = n

    def popback(self) -> int:
        return 0

    def resize(self) -> None:
        pass

    def getSize(self) -> int:
        return 0

    def getCapacity(self) -> int:
        return 0


arr = DynamicArray(capacity=4)
arr.pushback(n=8)
print(arr.arr[0])
