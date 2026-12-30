import tkinter as tk
from openai import OpenAI

# WARNING: Replace this with a newly regenerated API key
client = OpenAI(
    api_key='sk-bc66287d26d0c1983c6bb644d4d9c6ed4d39070bd0ea1d0b87bc245a57c23962',
    base_url="https://codex-everywhere.in/",  # SDK will POST to {base_url}/responses
    default_headers={
        "originator": "codex_cli_rs",
        "User-Agent": "codex_cli_rs/0.41.0 (Mac OS 15.1.0; arm64) Terminal",
    },
)


def chatgpt():
    input = entry.get()
    try:
        result = client.responses.create(
            model='gpt-5.6-sol',
            input=input,
            instructions="give me summary of the following text in 2 sentences"
        )
        output.delete("1.0",tk.END)
        output.insert(tk.END,result.output_text)
    except Exception as e:
        instructions = "give me summary of the following text in 2 sentences"
        output.delete("1.0",tk.END)
        output.insert(tk.END,e)


root = tk.Tk()
root.title("ChatGPT Search App")
root.geometry("800x600")

label = tk.Label(root, text="Chat GPT's search engeine", font=("arial", 30), background="blue", foreground="black")
label.pack(pady=10)

entry = tk.Entry(root, width=50, font=("Arial", 12))
entry.pack(pady=10)

search_button = tk.Button(root, text="Search", foreground="green", font=("Arial", 12), command=chatgpt)
search_button.pack(pady=5)

output = tk.Text(root, height=18, width=70, font=("Arial", 11), wrap=tk.WORD)
output.pack(pady=10)

quit_button = tk.Button(root, text="Quit", foreground="red", font=("Arial", 12), command=root.destroy)
quit_button.pack(pady=5)

root.mainloop()