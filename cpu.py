class CPU:
    def __init__(self):
        self.register = [0 for x in range(0,32)]
        self.register_index = 1
        self.program_counter = 0
        self.program_counter_increment_val = 4
        self.termination_condition = False

    def add(self,rd,rs,rt):
        self.register[int(rd)] = self.register[int(rs)] + self.register[int(rt)]

    def addi(self,rd,rs,immd):
        self.register[int(rd)] = self.register[int(rs)] + int(immd)

    def jump(self, target):
        self.program_counter = 0
        self.program_counter_increment_val = int(target) * 4

    def halt(self):
        self.termination_condition = True

    def increment_program_counter(self):
        self.program_counter += self.program_counter_increment_val
        self.program_counter_increment_val = 4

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
        print("instructions[instructions_index]", instructions[instructions_index])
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
            
            elif i == "J":
                self.jump(instruction[-1])
                print(instruction)

            elif i == "HALT":
                self.halt()


test = CPU()
while not test.termination_condition:
    instruction = test.fetch_instruction(test.program_counter)
    test.execute_instructions(instruction)
    test.increment_program_counter()
    print("register", test.register)
