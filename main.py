import customtkinter as ctk
import time
import pyautogui

# Give the user a moment to switch windows if needed
time.sleep(2)

def get_pixel_info(_):
    p = pyautogui.position()
    try:
        c = pyautogui.pixel(p[0], p[1])
        text = f"Position: {p}, Color: {c}"
        label_info.configure(text=text)
    except OSError:
        label_info.configure(text="Position outside of screen boundaries!")

# 🖼 Screenshot function with region and filename
def take_screenshot():
    try:
        # Get screen dimensions
        screen_w = root.winfo_screenwidth()
        screen_h = root.winfo_screenheight()

        l = int(entry_left.get()) if entry_left.get() else 0
        t = int(entry_top.get()) if entry_top.get() else 0
        w = int(entry_right.get()) - l if entry_right.get() else screen_w
        h = int(entry_bottom.get()) - t if entry_bottom.get() else screen_h
        
        filename = entry_filename.get()
        if not filename:
            label_info.configure(text="Please enter a filename for the screenshot!")
            return

        screenshot = pyautogui.screenshot(region=(l, t, w, h))
        screenshot.save(filename + ".png")
        label_info.configure(text=f"Screenshot saved as '{filename}.png'")
    except Exception as e:
        label_info.configure(text=f"Error: {e}")

# Start GUI
ctk.set_appearance_mode("Dark")
root = ctk.CTk()
root.geometry("500x550")
root.title("MpSc 1.1 - Pro Edition")
root.minsize(500, 550)
root.eval('tk::PlaceWindow . center')

label_info = ctk.CTkLabel(root, text="Press 'h' to get Mouse Position & Color!", font=("Arial", 14 ,"bold"))
label_info.pack(pady=10)

# 🧮 Input Fields for Screenshot Region
entry_frame = ctk.CTkFrame(root)
entry_frame.pack(pady=10)

entry_left = ctk.CTkEntry(entry_frame, placeholder_text="Left (X1)", width=120)
entry_left.grid(row=0, column=0, padx=5, pady=5)

entry_top = ctk.CTkEntry(entry_frame, placeholder_text="Top (Y1)", width=120)
entry_top.grid(row=0, column=1, padx=5, pady=5)

entry_right = ctk.CTkEntry(entry_frame, placeholder_text="Right (X2)", width=120)
entry_right.grid(row=1, column=0, padx=5, pady=5)

entry_bottom = ctk.CTkEntry(entry_frame, placeholder_text="Bottom (Y2)", width=120)
entry_bottom.grid(row=1, column=1, padx=5, pady=5)

# 📂 Filename Input
entry_filename = ctk.CTkEntry(entry_frame, placeholder_text="Filename", width=250)
entry_filename.grid(row=2, column=0, columnspan=2, padx=5, pady=10)

# 📝 Notes Field
label_notes = ctk.CTkLabel(root, text="Notes:", font=("Arial", 12))
label_notes.pack(pady=5)
text_notes = ctk.CTkTextbox(root, width=400, height=80, font=("Arial", 12))
text_notes.pack(pady=5)

# 📸 Screenshot Button
button_screenshot = ctk.CTkButton(root, text="📸 Take Screenshot 📸", font=("Arial", 14, "bold"), width=250, height=40, command=take_screenshot)
button_screenshot.pack(pady=10)

# Resolution Button
button_res = ctk.CTkButton(root, text="Show Screen Resolution", font=("Arial", 12), width=250, height=30, 
                           command=lambda: label_info.configure(text=f"Resolution: {root.winfo_screenwidth()}x{root.winfo_screenheight()}"))
button_res.pack(pady=5)

# ❌ Exit Button
button_exit = ctk.CTkButton(root, text="Exit", width=150, height=30, fg_color="transparent", border_width=1, command=root.destroy)
button_exit.pack(pady=20)

# 🧭 Key-Binding for Position & Color
root.bind('<h>', get_pixel_info)

root.mainloop()
