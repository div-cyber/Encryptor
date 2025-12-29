import random
import string
import tkinter as tk

# Allowed random characters
RANDOM_CHARS = string.ascii_letters + string.digits

# ---------------- ENCODE WORD ----------------
def encode_word(word):
    if len(word) < 1:
        return word

    shifted = word[1:] + word[0]
    start = ''.join(random.choices(RANDOM_CHARS, k=3))
    end = ''.join(random.choices(RANDOM_CHARS, k=3))
    return start + shifted + end


# ---------------- DECODE WORD ----------------
def decode_word(word):
    if len(word) <= 6:
        return word

    core = word[3:-3]
    return core[-1] + core[:-1]


# ---------------- SENTENCE ENCODE ----------------
def encode_sentence(sentence):
    words = sentence.split(" ")
    return " ".join(encode_word(word) for word in words)


# ---------------- SENTENCE DECODE ----------------
def decode_sentence(sentence):
    words = sentence.split(" ")
    return " ".join(decode_word(word) for word in words)


# ---------------- BUTTON FUNCTIONS ----------------
def encode_text():
    text = entry.get()
    output_label.config(text=encode_sentence(text))


def decode_text():
    text = entry.get()
    output_label.config(text=decode_sentence(text))


# ---------------- UI ----------------
root = tk.Tk()
root.title("Advanced Encoder & Decoder")
root.geometry("500x350")
root.resizable(False, False)

tk.Label(root, text="Advanced String Encoder & Decoder",
         font=("Arial", 16, "bold")).pack(pady=10)

entry = tk.Entry(root, width=55, font=("Arial", 12))
entry.pack(pady=10)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Encode", width=15, command=encode_text).pack(side="left", padx=10)
tk.Button(btn_frame, text="Decode", width=15, command=decode_text).pack(side="right", padx=10)

tk.Label(root, text="Output:", font=("Arial", 12, "bold")).pack(pady=5)

output_label = tk.Label(root, text="", font=("Arial", 12), wraplength=480)
output_label.pack(pady=5)

root.mainloop()
