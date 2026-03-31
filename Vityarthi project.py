import tkinter as tk

adviceThings = {
    "cold": "maybe try some warm soup or tea and just relax a bit",
    "headache": "drink some water and maybe rest your eyes away from phone",
    "stomach ache": "dont eat spicy food and like try something light",
    "sore throat": "warm water or honey tea feels nice sometimes",
    "fever": "rest and drink water... if it keeps going you should see doctor",
    "allergy": "try to avoid dust and stuff, maybe allergy tablet if needed",
    "cough": "drink warm water and avoid cold drinks for a bit",
    "body pain": "take rest and maybe do light stretching later",
    "back pain": "sit properly and dont stay in one position too long",
    "eye strain": "take a break from screens and blink more often",
    "vomiting": "drink small amounts of water slowly and eat light food",
    "diarrhea": "stay hydrated and avoid oily/spicy food",
    "stress": "try to relax, maybe listen to music or go for a walk",
    "tired": "you probably need proper sleep, dont ignore it",
    "dizziness": "sit down for a while and drink water",
    "acidity": "avoid junk food and dont lie down right after eating"
}

def getAdvice(txt):
    txt = txt.strip()
    low = txt.lower()

    if txt == "":
        return "please type something first"

    elif low in adviceThings:
        return (
            "for " + txt + " maybe try this:\n\n"
            + adviceThings[low]
            + "\n\nhope you feel better soon"
        )

    else:
        return (
            "sorry i dont have info about '" + txt + "'\n\n"
            "maybe ask a doctor if unsure\n"
            "or try typing like cold or headache"
        )

def showStuff(box, labels):
    txt = box.get()
    box.delete(0, tk.END)

    msg = getAdvice(txt)
    labels.config(text=msg)


def startGUI():
    win = tk.Tk()
    win.title("symptom helper thing")
    win.geometry("600x430")
    win.configure(bg="#e9fffd")

    top = tk.Label(win, text="symptom helper", font=("Arial", 20), bg="#e9fffd")
    top.pack(pady=15)

    note = tk.Label(
        win,
        text="this isnt medical advice btw just normal ideas",
        font=("Arial", 9, "italic"),
        bg="#e9fffd",
        fg="#bb0000"
    )
    note.pack()

    frame = tk.Frame(win, bg="#e9fffd")
    frame.pack(pady=18)

    ask = tk.Label(frame, text="what symptom do you have?", font=("Arial", 12), bg="#e9fffd")
    ask.pack(side=tk.LEFT)

    entryThing = tk.Entry(frame, width=26, font=("Arial", 12))
    entryThing.pack(side=tk.LEFT, padx=8)

    output = tk.Label(
        win,
        text="type something above and press the button",
        font=("Arial", 11),
        bg="#ffffff",
        fg="#222",
        wraplength=550,
        justify=tk.LEFT,
        relief=tk.RIDGE,
        bd=2,
        height=12,
        width=65,
        anchor="nw"
    )
    output.pack(pady=15)

    btn = tk.Button(
        win,
        text="get suggestion",
        command=lambda: showStuff(entryThing, output),
        font=("Arial", 12, "bold"),
        bg="#0b8b82",
        fg="#ffffff",
        padx=10,
        pady=6
    )
    btn.pack()

    win.mainloop()
    
def startCLI():
    print("=== symptom helper (command line) ===")
    print("type 'exit' to quit\n")

    while True:
        user = input("enter your symptom: ")

        if user.lower() == "exit":
            print("ok take care ")
            break

        print("\n" + getAdvice(user) + "\n")


if __name__ == "__main__":
    mode = input("type 'gui' for window or 'cli' for command line: ").lower()

    if mode == "cli":
        startCLI()
    else:
        startGUI()