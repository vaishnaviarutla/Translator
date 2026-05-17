from gtts import gTTS
from playsound import playsound
from tkinter import *
from tkinter import ttk
from googletrans import Translator, LANGUAGES

# Create translator object
translator = Translator()


# Function to translate text
def translate_text():
    source_lang = source_combo.get()
    target_lang = target_combo.get()
    text = input_text.get("1.0", END)

    try:
        translated = translator.translate(
            text,
            src=language_dict[source_lang],
            dest=language_dict[target_lang]
        )

        output_text.delete("1.0", END)
        output_text.insert(END, translated.text)

    except Exception as e:
        output_text.delete("1.0", END)
        output_text.insert(END, "Error: " + str(e))
def speak_text():

    # Get translated text
    text = output_text.get("1.0", END)

    # Convert text to speech
    speech = gTTS(text=text, lang='en')

    # Save audio file
    speech.save("voice.mp3")

    # Play audio
    playsound("voice.mp3")

# Main window
root = Tk()
root.title("Language Translation Tool")
root.geometry("700x500")
root.config(bg="lightblue")

# Language dictionary
language_dict = {v.title(): k for k, v in LANGUAGES.items()}

# Heading
Label(root, text="Language Translation Tool",
      font=("Arial", 20, "bold"),
      bg="lightblue").pack(pady=10)

# Input Text
Label(root, text="Enter Text:",
      font=("Arial", 12),
      bg="lightblue").pack()

input_text = Text(root, height=7, width=60)
input_text.pack(pady=5)

# Frame for dropdowns
frame = Frame(root, bg="lightblue")
frame.pack(pady=10)

# Source language
source_combo = ttk.Combobox(
    frame,
    values=list(language_dict.keys()),
    width=25
)
source_combo.set("English")
source_combo.grid(row=0, column=0, padx=10)

# Target language
target_combo = ttk.Combobox(
    frame,
    values=list(language_dict.keys()),
    width=25
)
target_combo.set("Hindi")
target_combo.grid(row=0, column=1, padx=10)

# Translate Button
Button(root,
       text="Translate",
       font=("Verdana", 12, "bold"),
       bg="Red",
       fg="white",
       command=translate_text).pack(pady=10)
Button(root,
       text="Speak",
       font=("Arial",12,"bold"),
       bg="blue",
       fg="white",
       command=speak_text).pack(pady=5)

# Output Text
Label(root, text="Translated Text:",
      font=("Arial", 12),
      bg="lightblue").pack()

output_text = Text(root, height=7, width=60)
output_text.pack(pady=5)

# Run application
root.mainloop()

#optional
root.clipboard_clear()
root.clipboard_append(output_text.get("1.0", END))
