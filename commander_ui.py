from agent import process_instruction
def run_cli():
    print("ImpacterAgent: Ready for your command.")
    while True:
        instruction = input("\\nWhat should I do next? (or 'quit'): ")
        if instruction.lower() == "quit":
            break
        process_instruction(instruction)
if __name__ == "__main__":
    run_cli()
