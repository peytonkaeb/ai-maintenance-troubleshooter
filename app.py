import requests
import tkinter as tk
from tkinter import scrolledtext
from maintenance_kb import ERROR_CODES

openai_api_key = {api-Key}
if openai_api_key is None: raise ValueError("API key is not set.")


url = "https://api.openai.com/v1/chat/completions"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {openai_api_key}"
}


#gets the message from user input
def send_message():
    user_input = entry.get()

    if user_input.strip().lower() == "exit":
        root.destroy()
        return

    chat_window.insert(tk.END, "You: " + user_input + "\n")
    reply = get_response(user_input)
    chat_window.insert(tk.END, "Bot: " + reply + "\n\n")
    entry.delete(0, tk.END)


def get_response(user_input):

    code = user_input.strip().upper()

    if code in ERROR_CODES:
        entry = ERROR_CODES[code]
        return (
            f"{code}: {entry['meaning']}\n\n"
            "Steps:\n" + "\n".join(entry["solution"])
        )

    return ask_chatbot(user_input)


# Sends user input to the OpenAI API and returns AI-generated response.
def ask_chatbot(user_input):
    data = {
        "model": "gpt-3.5-turbo",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a manufacturing maintenance troubleshooting assistant. "
                    "Provide clear causes and step-by-step fixes for machine issues."
                )
            },
            {
                "role": "user",
                "content": user_input
            }
        ]
    }

    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 200:
        return response.json()['choices'][0]['message']['content']
    else:
        return f"Error: {response.status_code}"






#setting chatbox characteristics
root = tk.Tk()
root.title("AI Maintenance Troubleshooter")
root.geometry("600x500")

# Scrollable chat window 
chat_window = scrolledtext.ScrolledText(root, wrap=tk.WORD)
chat_window.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry = tk.Entry(root, width=50)
entry.pack(padx=10, pady=5, side=tk.LEFT, expand=True, fill=tk.X)

send_button = tk.Button(root, text="Send", command=send_message)
send_button.pack(padx=10, pady=5)

root.mainloop()