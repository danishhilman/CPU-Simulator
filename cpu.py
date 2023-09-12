from cache import Cache
from memory import MainMemory

class CPU:
    def __init__(self):
        self.register = [0 for x in range(0,32)]
        self.return_address_register = 31
        self.program_counter = 0
        self.program_counter_increment_val = 4
        self.program_counter_decrement_val = 4
        self.curr_instruction = None
        self.termination_condition = False
        self.main_memory = MainMemory()
        self.cache = Cache()
        self.cache_status = False
        with open('instruction_input.txt', 'r') as file:
            self.instruction_file = str(file.read())

    #ALU starts
    def add(self,rd,rs,rt):
        self.register[int(rd)] = self.register[int(rs)] + self.register[int(rt)]
        #ADD, Rd, Rs, Rt

    def addi(self,rd,rs,immd):
        self.register[int(rd)] = self.register[int(rs)] + int(immd)
        #ADDI, Rt, Rs, immd

    def sub(self,rd,rs,rt):
        self.register[int(rd)] = self.register[int(rs)] - self.register[int(rt)]
        #SUB, Rd, Rs, Rt

    def slt(self,rd,rs,rt):
        if self.register[int(rs)] < self.register[int(rt)]:
            self.register[int(rd)] = 1
        else:
            self.register[int(rd)] = 0 
        #SLT, Rd, Rs, Rt

    def bne(self,rs,rt,offset):
        if int(offset) > -32768 and int(offset) < 32767:
            if self.register[int(rs)] != self.register[int(rt)]:
                if int(offset) >= 0:
                    self.program_counter_increment_val = int(offset) * 4
                elif int(offset) < 0:
                    self.program_counter_decrement_val = abs(int(offset)) * 4
                    self.decrement_program_counter()
        #BNE, Rs, Rt, offset
    #ALU ends

    #Control Unit start
    def sw(self, rt, offset, rs):
        rt, offset, rs = int(rt), int(offset), int(rs)
        address = self.register[rs] + offset
        if self.cache_status == False:
            self.main_memory.write(address, self.register[rt])
        elif self.cache_status == True:
            self.cache.write(address, self.register[rt], self.main_memory)
        #SW, Rt, offset, Rs 

    def lw(self, rt, offset, rs):
        rt, offset, rs = int(rt), int(offset), int(rs)
        address = self.register[rs] + offset
        if self.cache_status == False:
            val = self.main_memory.read(address)
        elif self.cache_status == True:
            val = self.cache.read(address, self.main_memory)
        self.register[rt] = val
        #LW, Rt, offset, Rs

    def cache_func(self, code):
        code = int(code)
        if code == 0:
            self.cache_status = False
            self.cache.flush(self.main_memory)
        if code == 1:
            self.cache_status = True
        if code == 2:
            self.cache.flush(self.main_memory)
        #CACHE, code

    def jump(self, target):
        self.program_counter = 0
        self.program_counter_increment_val = int(target) * 4
        #J, target

    def jump_and_link(self,target):
        self.register[self.return_address_register] = (self.program_counter+4)
        self.jump(int(target))
        #JAL, target

    def halt(self):
        self.termination_condition = True
        #HALT, ;

    def increment_program_counter(self):
        self.program_counter += self.program_counter_increment_val
        self.program_counter_increment_val = 4
    
    def decrement_program_counter(self):
        self.program_counter -= (self.program_counter_decrement_val+4)
        self.program_counter_decrement_val = 4

    def fetch_instruction(self, address):
        instructions = self.instruction_file.split('\n')
        self.program_counter = address
        instructions_index = self.program_counter // 4
        if instructions_index > (len(instructions)-1):
            raise Exception("Invalid Instruction Address")
        return instructions[instructions_index]

    def execute_instructions(self, instruction):
        instruction = instruction.split(',')
        self.curr_instruction = instruction
        for i in instruction:
            if i == "ADDI":
                self.addi(instruction[-3], instruction[-2], instruction[-1])
            elif i == "ADD":
                self.add(instruction[-3], instruction[-2], instruction[-1])
            elif i == "SUB":
                self.sub(instruction[-3], instruction[-2], instruction[-1])
            elif i == "SLT":
                self.slt(instruction[-3], instruction[-2], instruction[-1])
            elif i == "BNE":
                self.bne(instruction[-3], instruction[-2], instruction[-1])
            elif i == "SW":
                self.sw(instruction[-3], instruction[-2], instruction[-1])
            elif i == "LW":
                self.lw(instruction[-3], instruction[-2], instruction[-1])
            elif i == "CACHE":
                self.cache_func(instruction[-1])
            elif i == "J":
                self.jump(instruction[-1])
            elif i == "JAL":
                self.jump_and_link(instruction[-1])
            elif i == "HALT":
                self.halt()
    #Control Unit ends

#TEST
if __name__ == "__main__":
    test = CPU()
    while not test.termination_condition:
        instruction = test.fetch_instruction(test.program_counter)
        test.execute_instructions(instruction)
        test.increment_program_counter()
        print(f"instruction: {test.curr_instruction}")
        print(f"PC: {test.program_counter}, RA: {test.register[test.return_address_register]}, CACHE_STATUS: {test.cache_status}\nRegister: {test.register},\nMainMemory: {test.main_memory.data},\nCache: {test.cache.data}\n")