class Cache:
    def __init__(self):
        self.fifo_indices = [0, 2, None, None]
        self.sets = 2 #2-way set-associative 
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
        return self.fifo_indices[set_number]

    def read(self, address, main_memory):
        for entry in self.data:
            if entry["tag"] == address:
                return entry["data"]
        else:
            self.write(address, main_memory.read(address), main_memory)
            
    #Write Policy
    #write-back
    def write(self, address, data, main_memory):
        for entry in self.data:
            if entry["tag"] == address:
                entry["data"] = data
                return
        set_number = address % self.sets
        index = self.fifo_policy(set_number)
        if self.data[index]["tag"] != None:
            main_memory.write(self.data[index]["tag"], self.data[index]["data"])
            self.data[index] = {"tag": address, "data": data}

        else:
            self.data[index] = {"tag": address, "data": data}

    def flush(self, main_memory):
        for entry in self.data:
            if entry["tag"] != None:
                main_memory.write(entry["tag"], entry["data"])
                entry["tag"], entry["data"] = None, ""