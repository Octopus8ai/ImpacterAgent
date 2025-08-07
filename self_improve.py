from gpt_client import ask_gpt
def self_improve_plugin(plugin_path, improvement_goal):
    with open(plugin_path, "r") as f:
        code = f.read()
    prompt = (
        f"You are an expert Python developer. "
        f"Improve this plugin to: {improvement_goal}\\n"
        f"Here is the code:\\n{code}\\n\\n"
        f"Return only the improved code."
    )
    improved_code = ask_gpt(prompt, max_new_tokens=1024)
    with open(plugin_path + ".bak", "w") as f:
        f.write(code)
    with open(plugin_path, "w") as f:
        f.write(improved_code)
    return improved_code
