class MainMemory:
    def __init__(self):
        self.data = [0 for x in range(0,16)]

    def write(self, address, val=None):
        if address < 0 or address > len(self.data):
            raise Exception("Invalid Memory Address")
        self.data[address] = val
        return self.data[address]
    
    def read(self, address):
        if address < 0 or address > len(self.data):
            raise Exception("Invalid Memory Address")
        return self.data[address]