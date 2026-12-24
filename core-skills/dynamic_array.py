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
        if self.length == self.capacity:
            self.resize()
        last_index = self.length
        self.arr[last_index] = n
        self.length += 1

    def popback(self) -> int:
        return 0

    def resize(self) -> None:
        array_values = self.arr
        new_capacity = self.capacity * 2
        new_array = [0] * new_capacity
        for i in range(len(array_values)):
            new_array[i] = array_values[i]
        self.capacity = new_capacity
        self.arr = new_array

    def getSize(self) -> int:
        return 0

    def getCapacity(self) -> int:
        return 0


arr = DynamicArray(capacity=4)
arr.pushback(n=8)
arr.pushback(n=4)
arr.pushback(n=7)
arr.pushback(n=1)
arr.pushback(n=2)
print(arr.length)
