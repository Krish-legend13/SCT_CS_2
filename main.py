import os
from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
from encryption import encrypt_image, decrypt_image

# Global variables
uploaded_image_path = None

def upload_image():
    global uploaded_image_path
    uploaded_image_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg")])
    if uploaded_image_path:
        show_image(uploaded_image_path, original_label)

def show_image(path, label):
    img = Image.open(path).resize((250, 200))
    img_tk = ImageTk.PhotoImage(img)
    label.config(image=img_tk)
    label.image = img_tk  # Keep reference

def encrypt_action():
    global uploaded_image_path
    if not uploaded_image_path:
        messagebox.showerror("Error", "Please upload an image first!")
        return

    try:
        key = int(key_entry.get())
    except:
        messagebox.showerror("Error", "Please enter a valid numeric key!")
        return

    os.makedirs("output", exist_ok=True)
    encrypted_path = "output/encrypted.png"
    encrypt_image(uploaded_image_path, encrypted_path, key)
    show_image(encrypted_path, encrypted_label)

def decrypt_action():
    global uploaded_image_path
    if not uploaded_image_path:
        messagebox.showerror("Error", "Please upload an image first!")
        return

    try:
        key = int(key_entry.get())
    except:
        messagebox.showerror("Error", "Please enter a valid numeric key!")
        return

    os.makedirs("output", exist_ok=True)
    decrypted_path = "output/decrypted.png"
    decrypt_image("output/encrypted.png", decrypted_path, key)
    show_image(decrypted_path, decrypted_label)

# GUI
root = Tk()
root.title("🔒 Image Encryption Tool")
root.geometry("900x500")
root.configure(bg="#1e1e2e")

# Buttons & key input
upload_btn = Button(root, text="Upload Image", command=upload_image, bg="lightblue")
upload_btn.pack(pady=10)

key_entry = Entry(root, width=20)
key_entry.pack(pady=5)
key_entry.insert(0, "Enter Key")

encrypt_btn = Button(root, text="Encrypt", command=encrypt_action, bg="lightgreen")
encrypt_btn.pack(pady=5)

decrypt_btn = Button(root, text="Decrypt", command=decrypt_action, bg="orange")
decrypt_btn.pack(pady=5)

# Image preview labels
frame = Frame(root, bg="#1e1e2e")
frame.pack(pady=20)

original_label = Label(frame, text="Original Image", bg="#1e1e2e", fg="white")
original_label.grid(row=0, column=0, padx=10)

encrypted_label = Label(frame, text="Encrypted Image", bg="#1e1e2e", fg="white")
encrypted_label.grid(row=0, column=1, padx=10)

decrypted_label = Label(frame, text="Decrypted Image", bg="#1e1e2e", fg="white")
decrypted_label.grid(row=0, column=2, padx=10)

root.mainloop()
