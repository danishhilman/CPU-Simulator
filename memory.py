class Memory:
    def __init__(self, name=""):
        self.name = name

    def write(self, data=None, index=None, val=None, main_memory=False):
        if main_memory == True:
            if index < 0 or index > len(data):
                raise Exception("Invalid Memory Address")
            data[index] = val
            return data[index]
  
    def read(self, data=None, index=None, main_memory=False):
        if main_memory == True:
            if index < 0 or index > len(data):
                raise Exception("Invalid Memory Address")
            return data[index]
    
class MainMemory(Memory):

    def __init__(self):
        super().__init__("MainMemory")
        self.data = [0 for x in range(0,16)]

    def write(self, index, val):
        super().write(data=self.data, index=index, val=val, main_memory=True)

    def read(self,index):
        return super().read(data=self.data, index=index, main_memory=True)
        