from structures import Stack, Queue

def test_stack():
    s = Stack()
    s.push(1); s.push(2)
    assert s.peek()==2
    assert s.pop()==2
    assert s.pop()==1
    assert s.empty()

def test_queue():
    q = Queue()
    q.push(1); q.push(2)
    assert q.peek()==1
    assert q.pop()==1
    assert q.pop()==2
    assert q.empty()
