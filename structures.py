class Stack:
    def __init__(self): self._data=[]
    def push(self, x): self._data.append(x)
    def pop(self): return self._data.pop()
    def peek(self): return self._data[-1] if self._data else None
    def empty(self): return len(self._data)==0

class Queue:
    def __init__(self): self._data=[]
    def push(self, x): self._data.append(x)
    def pop(self): return self._data.pop(0)
    def peek(self): return self._data[0] if self._data else None
    def empty(self): return len(self._data)==0
