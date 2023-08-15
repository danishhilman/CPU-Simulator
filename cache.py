from memory import Memory, MainMemory

class Cache(Memory):
    def __init__(self):
        super().__init__("Cache")
        self.fifo_index = 0
        self.fifo_indices = [0, 2, None, None]
        self.sets = 2
        self.data = [
        {"tag": None, "data": ""},
        {"tag": None, "data": ""},
        {"tag": None, "data": ""},
        {"tag": None, "data": ""},
        ]

    #Replacement policy
    #FIFO
    def fifo_policy(self, set_number):
        self.fifo_indices[set_number] += 1
        if self.fifo_indices[set_number] == len(self.data)/self.sets+(set_number*int(len(self.data)/self.sets)):
            self.fifo_indices[set_number] = set_number*int(len(self.data)/self.sets)
        print("\nset number =", set_number)
        print("\nret value =", self.fifo_indices[set_number])
        return self.fifo_indices[set_number]

    #Associativity
    #2-way set-associative 

    #Write Policy
    #write-back

    def read(self, target):
        for i in self.data:
            if (i["tag"]) == target:
                return i["data"]

    def write(self, address, data):
        set_number = address % self.sets
        index = self.fifo_policy(set_number)
        self.data[index] = {"tag": address, "data": data}
        

test_cache = Cache()
