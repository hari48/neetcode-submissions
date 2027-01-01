from _heapq import heapify
class Solution:
    def heapify(self, arr: List[int]):
        self.heap = arr
        self.heap.append(arr[0])
        self.heap[0] = 0
        size = len(self.heap)

        curr = (size - 1) // 2
        while curr > 0:
            i = curr
            while 2*i < size:
                if (2*i+1) < size and (self.heap[2*i+1] > self.heap[2*i]) and (self.heap[2*i+1] > self.heap[i]):
                    tmp = self.heap[i]
                    self.heap[i] = self.heap[2*i+1]
                    self.heap[2*i+1] = tmp
                    i = 2*i+1

                elif self.heap[2*i] > self.heap[i]:
                    tmp = self.heap[i]
                    self.heap[i] = self.heap[2*i]
                    self.heap[2*i] = tmp
                    i = 2*i

                else:
                    break

            curr -= 1
        #print("heap created: ", self.heap)

    def push(self, val):
        self.heap.append(val)
        i = len(self.heap) - 1
        while i > 1 and self.heap[i // 2] < self.heap[i]:
            tmp = self.heap[i]
            self.heap[i] = self.heap[i//2]
            self.heap[i//2] = tmp
            i = i // 2

        #print("heap push: ", self.heap)


    def pop(self) -> int:
        if len(self.heap) < 3:
            return self.heap.pop()

        res = self.heap[1]
        self.heap[1] = self.heap.pop()
        i = 1
        while 2 * i < len(self.heap):
            if (2*i + 1) < len(self.heap) and self.heap[2*i+1] > self.heap[2*i] and self.heap[2*i+1] > self.heap[i]:
                tmp = self.heap[i]
                self.heap[i] = self.heap[2*i+1]
                self.heap[2*i+1] = tmp
                i = 2*i+1

            elif self.heap[2*i] > self.heap[i]:
                tmp = self.heap[i]
                self.heap[i] = self.heap[2*i]
                self.heap[2*i] = tmp
                i = 2*i

            else:
                break
        #print("heap pop: ", self.heap)
        return res

        


    def lastStoneWeight(self, stones: List[int]) -> int:
        self.heapify(stones)
        while(len(self.heap) > 2):
            stone1 = self.pop()
            stone2 = self.pop()
            self.push(stone1 - stone2)

        return self.heap[1]