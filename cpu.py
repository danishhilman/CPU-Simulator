class CPU:
    def __init__(self):
        self.register = [0 for x in range(0,32)]
        self.register_index = 1

    def add(self,rd,rs,rt):
        self.register[int(rd)] = self.register[int(rs)] + self.register[int(rt)]

    def addi(self,rd,rs,immd):
        self.register[int(rd)] = self.register[int(rs)] + int(immd)

    def halt(self):
        exit()

    def run_instructions(self):
        with open('instruction_input.txt', 'r') as file:
            instruction_file = str(file.read())

        instructions = instruction_file.replace('\n',',').split(',')
        print(instructions)
        counter = 0
        for instruction in instructions:
            print("instruction", instruction)
            print("counter", counter)
            counter += 1

            if instruction == "ADDI":
                print(instructions[counter], instructions[counter+1], instructions[counter+2])
                self.addi(instructions[counter], instructions[counter+1], instructions[counter+2])
                print(instruction)
                
            
            elif instruction == "ADD":
                self.add(instructions[counter], instructions[counter+1], instructions[counter+2])
                print(instruction)
                

            elif instruction == "HALT":
                print(self.register)
                self.halt()

test = CPU()
test.run_instructions()