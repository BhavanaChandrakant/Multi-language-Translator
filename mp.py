from tkinter import Tk, Label, Button, Text, ttk
from googletrans import Translator, LANGUAGES

def get_language_code(language):
    for code, lang in LANGUAGES.items():
        if lang == language:     # checks if the selected language name matches the current dictionary value 
            return code

def translate_text():
    text = input_text.get("1.0", "end-1c")
    from_language = from_lang_combo.get()
    to_language = to_lang_combo.get()
    
    try:
        from_code = get_language_code(from_language)
        to_code = get_language_code(to_language)
        translation = translator.translate(text, src=from_code, dest=to_code)
        output_text.delete("1.0", "end")
        output_text.insert("end", translation.text)
    except Exception as e:
        output_text.delete("1.0", "end")
        output_text.insert("end", f"Error: {e}")

# Initialize GUI
root = Tk()
root.title("Multi-Language Translator")
root.geometry("500x400")
root['bg'] = 'powder blue' # Set background color  

translator = Translator()
languages = list(LANGUAGES.values())

# Language Dropdowns
Label(root, text="From Language:").pack()
from_lang_combo = ttk.Combobox(root, values=languages)
from_lang_combo.pack()
from_lang_combo.set("english")

Label(root, text="To Language:").pack()
to_lang_combo = ttk.Combobox(root, values=languages)
to_lang_combo.pack()
to_lang_combo.set("spanish")

# Input and Output Text Areas
Label(root, text="Enter Text:").pack()
input_text = Text(root, height=5, width=50)
input_text.pack()

Label(root, text="Translated Text:").pack()
output_text = Text(root, height=5, width=50)
output_text.pack()

# Translate Button
Button(root, text="Translate", command=translate_text).pack()

root.mainloop()