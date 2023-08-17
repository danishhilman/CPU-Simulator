from cache import Cache
from memory import MainMemory

class CPU:
    def __init__(self):
        self.register = [0 for x in range(0,32)]
        self.return_address_register = 31
        self.register_index = 1
        self.program_counter = 0
        self.program_counter_increment_val = 4
        self.program_counter_decrement_val = 4
        self.termination_condition = False
        self.main_memory = MainMemory()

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

    def sw(self, rt, offset, rs):
        rt, offset, rs = int(rt), int(offset), int(rs)
        address = self.register[rs] + offset
        self.main_memory.write(address, self.register[rt])
        #SW, Rt, offset, Rs 

    def lw(self, rt, offset, rs):
        rt, offset, rs = int(rt), int(offset), int(rs)
        address = self.register[rs] + offset
        val = self.main_memory.read(address)
        self.register[rt] = val
        #LW, Rt, offset, Rs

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
        with open('instruction_input.txt', 'r') as file:
            instruction_file = str(file.read())

        instructions = instruction_file.split('\n')
        self.program_counter = address
        instructions_index = self.program_counter // 4
        if instructions_index > (len(instructions)-1):
            raise Exception("Invalid Instruction Address")
        print("instructions", instructions)
        print("instructions_index", instructions_index)
        return instructions[instructions_index]

    def execute_instructions(self, instruction):
        instruction = instruction.split(',')
        print("instruction", instruction)
        for i in instruction:
            print("i", i)

            if i == "ADDI":
                print(instruction[-3], instruction[-2], instruction[-1])
                self.addi(instruction[-3], instruction[-2], instruction[-1])
                print(instruction)
                
            elif i == "ADD":
                self.add(instruction[-3], instruction[-2], instruction[-1])
                print(instruction)

            elif i == "SUB":
                self.sub(instruction[-3], instruction[-2], instruction[-1])
                print(instruction)

            elif i == "SLT":
                self.slt(instruction[-3], instruction[-2], instruction[-1])
                print(instruction)

            elif i == "BNE":
                self.bne(instruction[-3], instruction[-2], instruction[-1])
                print(instruction)

            elif i == "SW":
                self.sw(instruction[-3], instruction[-2], instruction[-1])
                print(instruction)

            elif i == "LW":
                self.lw(instruction[-3], instruction[-2], instruction[-1])
                print(instruction)
            
            elif i == "J":
                self.jump(instruction[-1])
                print(instruction)

            elif i == "JAL":
                self.jump_and_link(instruction[-1])
                print(instruction)

            elif i == "HALT":
                self.halt()


test = CPU()
while not test.termination_condition:
    print("program_counter", test.program_counter)
    print("register", test.register)
    print("return address register", test.register[test.return_address_register])
    print("main_memory.data = ",test.main_memory.data)
    instruction = test.fetch_instruction(test.program_counter)
    test.execute_instructions(instruction)
    test.increment_program_counter()
