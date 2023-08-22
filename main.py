from cpu import CPU

if __name__ == "__main__":
    CPU = CPU()
    while not CPU.termination_condition:
        instruction = CPU.fetch_instruction(CPU.program_counter)
        CPU.execute_instructions(instruction)
        CPU.increment_program_counter()
        print(f"PC: {CPU.program_counter}, RA: {CPU.register[CPU.return_address_register]}, CACHE_STATUS: {CPU.cache_status},\nCURRENT INSTRUCTION: {CPU.curr_instruction}\nRegister: {CPU.register},\nMainMemory: {CPU.main_memory.data},\nCache: {CPU.cache.data}\n")