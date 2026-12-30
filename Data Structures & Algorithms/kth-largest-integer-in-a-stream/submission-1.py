class KthLargest:

    def push(self, val):
        self.heap.append(val)
        i = len(self.heap) - 1

        while i>1 and self.heap[i] < self.heap[i // 2]:
            tmp = self.heap[i]
            self.heap[i] = self.heap[i // 2]
            self.heap[i // 2] = tmp
            i = i // 2

        if(len(self.heap) > self.k + 1):
            self.pop()
        #print("Heap: ", self.heap)

    def pop(self):
        self.heap[1] = self.heap.pop()
        i = 1
        # Percolate down
        while 2 * i < len(self.heap):
            if (2 * i + 1 < len(self.heap) and 
            self.heap[2 * i + 1] < self.heap[2 * i] and 
            self.heap[i] > self.heap[2 * i + 1]):
                # Swap right child
                tmp = self.heap[i]
                self.heap[i] = self.heap[2 * i + 1]
                self.heap[2 * i + 1] = tmp
                i = 2 * i + 1
            elif self.heap[i] > self.heap[2 * i]:
                # Swap left child
                tmp = self.heap[i]
                self.heap[i] = self.heap[2 * i]
                self.heap[2 * i] = tmp
                i = 2 * i
            else:
                break

    def __init__(self, k: int, nums: List[int]):
        self.heap = [0]
        self.k = k
        for num in nums:
            self.push(num)
        

    def add(self, val: int) -> int:
        self.push(val)
        return self.heap[1]

        
