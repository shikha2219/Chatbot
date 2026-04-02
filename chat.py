import tkinter as tk
from PIL import Image, ImageTk
import random
import datetime

# ---------------- Chatbot logic ----------------
responses = {
    "hello": ["Hi!", "Hello there!", "Hey 👋"],
    "how are you": ["I'm fine!", "Doing great!", "All good 😄"],
    "your name": ["I'm your Python chatbot 🤖"],
}

def get_response(user):
    user = user.lower()
    if user == "bye":
        return "Goodbye 👋"
    elif user in responses:
        return random.choice(responses[user])
    elif "time" in user:
        return "🕒 " + datetime.datetime.now().strftime("%H:%M:%S")
    elif "date" in user:
        return "📅 " + str(datetime.date.today())
    elif "calculate" in user:
        try:
            expr = user.replace("calculate", "").strip()
            return "🧮 " + str(eval(expr))
        except:
            return "Invalid calculation"
    elif "joke" in user:
        jokes = [
            "😂 Why do programmers hate bugs? Because they bug them!",
            "😎 Python is easy because it's powerful!",
        ]
        return random.choice(jokes)
    else:
        return "🤔 I don't understand that."

# ---------------- GUI Setup ----------------
root = tk.Tk()
root.title("Chatbot")
root.geometry("480x600")

canvas = tk.Canvas(root, width=480, height=550, highlightthickness=0)
canvas.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
chat_height = 10

# ---------------- Load static wallpaper ----------------
wallpaper_image = Image.open("wallpaper.jpg")  # Replace with your wallpaper path
bg_img = ImageTk.PhotoImage(wallpaper_image.resize((480, 550)))
canvas.create_image(0, 0, anchor="nw", image=bg_img)

# ---------------- Rounded rectangle helper ----------------
def create_rounded_rectangle(x1, y1, x2, y2, radius=15, **kwargs):
    points = [
        x1+radius, y1,
        x2-radius, y1,
        x2, y1,
        x2, y1+radius,
        x2, y2-radius,
        x2, y2,
        x2-radius, y2,
        x1+radius, y2,
        x1, y2,
        x1, y2-radius,
        x1, y1+radius,
        x1, y1
    ]
    return canvas.create_polygon(points, smooth=True, **kwargs)

# ---------------- Chat bubble ----------------
def add_bubble(text, sender):
    global chat_height
    padding = 10
    max_width = 300

    words = text.split()
    lines = []
    line = ""
    for word in words:
        if len(line + word) > 35:
            lines.append(line)
            line = ""
        line += word + " "
    lines.append(line)

    bubble_height = 20*len(lines)+padding
    y = chat_height

    if sender=="bot":
        x = 20
        fill_color = "#128C7E"
        shadow_color = "#075e54"
    else:
        x = canvas.winfo_width()-max_width-20
        fill_color = "#25d366"
        shadow_color = "#1ebc53"

    # Bubble shadow
    create_rounded_rectangle(x+2, y+2, x+max_width+2, y+bubble_height+2, radius=15, fill=shadow_color, outline="")
    # Bubble
    create_rounded_rectangle(x, y, x+max_width, y+bubble_height, radius=15, fill=fill_color, outline="")

    # Text
    for i, line in enumerate(lines):
        canvas.create_text(
            x+10 if sender=="bot" else x+max_width-10,
            y+10+i*20,
            text=line.strip(),
            anchor='nw' if sender=="bot" else 'ne',
            font=("Helvetica", 11),
            fill="white"
        )

    chat_height += bubble_height+10
    canvas.config(scrollregion=(0,0,480,chat_height))
    canvas.yview_moveto(1)

# ---------------- Send message ----------------
def send_message(event=None):
    user_input = entry.get().strip()
    if not user_input:
        return
    add_bubble(user_input, "user")
    response = get_response(user_input)
    add_bubble(response, "bot")
    entry.delete(0, tk.END)
    if user_input.lower() == "bye":
        root.after(1000, root.destroy)

# ---------------- Input field ----------------
input_frame = tk.Frame(root, bg="#075e54", bd=0, highlightthickness=0)
input_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=10, pady=5)

entry = tk.Entry(input_frame, font=("Helvetica", 12), bg="#075e54", fg="white", insertbackground="white", bd=0, relief="flat")
entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10, pady=10)

send_button = tk.Button(input_frame, text="Send", command=send_message, bg="#25d366", fg="white", font=("Helvetica", 10, "bold"), bd=0)
send_button.pack(side=tk.RIGHT, padx=5, pady=10)

root.bind('<Return>', send_message)
root.mainloop()