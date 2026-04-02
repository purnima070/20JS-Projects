
import tkinter as tk
from PIL import Image, ImageTk
from tkinter.filedialog import askopenfilename

def show_image(file_path):
    try:
        
        img = Image.open(file_path)
    except IOError:
        
        print("Error: Cannot open image file.")
        return

    root = tk.Tk()
    root.title("My Image Viewer")

    tk_img = ImageTk.PhotoImage(img)

    label = tk.Label(root, image=tk_img)
    label.image = tk_img   

    
    root.mainloop()


def main():
    
    file_path = askopenfilename(
        title="Select an image file",
        filetypes=[("Image files", "*.bmp *.jpg *.jpeg *.png")]
    )

    if file_path:
        show_image(file_path)
    else:
        print("No file selected.")

if __name__ == "__main__":
    main()