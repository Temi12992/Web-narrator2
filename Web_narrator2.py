import requests
from bs4 import BeautifulSoup
import pyttsx3
import time
import tkinter as tk
from tkinter import scrolledtext, messagebox

def get_web_text(url):
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        # Remove script and style tags
        for tag in soup(["script", "style"]):
            tag.extract()

        # Extract text
        text = soup.get_text(separator=" ", strip=True)
        return text
    except Exception as e:
        return None

def narrate_with_pyttsx3(text, speed=175, voice_id=None, chunk_size=500, pause=0.1):
    engine = pyttsx3.init()
    engine.setProperty("rate", speed)

    if voice_id:
        try:
            engine.setProperty("voice", voice_id)
        except:
            pass

    for i in range(0, len(text), chunk_size):
        chunk = text[i:i + chunk_size]
        engine.say(chunk)
        engine.runAndWait()
        time.sleep(pause)

def start_narration():
    url = url_entry.get().strip()
    if not url:
        messagebox.showwarning("Missing URL", "Please enter a website URL.")
        return

    output_box.delete(1.0, tk.END)
    output_box.insert(tk.END, "🔍 Fetching content...\n\n")

    text = get_web_text(url)

    if not text:
        output_box.insert(tk.END, "❌ Failed to fetch webpage.\n")
        return

    # Display text
    output_box.insert(tk.END, text[:3000])  # show first part

    output_box.insert(tk.END, "\n\n🎙️ Speaking aloud...\n")
    root.update()

    narrate_with_pyttsx3(text[:3000])

    output_box.insert(tk.END, "\n\n✅ Done narrating!")

# -----------------------
#   TKINTER GUI SETUP
# -----------------------

root = tk.Tk()
root.title("Web Narrator")
root.geometry("700x500")

title_label = tk.Label(root, text="Enter Website URL:", font=("Arial", 12))
title_label.pack(pady=5)

url_entry = tk.Entry(root, width=60)
url_entry.pack(pady=5)

speak_button = tk.Button(root, text="Narrate Webpage", command=start_narration)
speak_button.pack(pady=10)

output_box = scrolledtext.ScrolledText(root, width=80, height=20)
output_box.pack(pady=10)

root.mainloop()
