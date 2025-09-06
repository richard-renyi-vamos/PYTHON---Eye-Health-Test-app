import tkinter as tk
from PIL import Image, ImageTk, ImageDraw, ImageFont

# Function to generate a Snellen chart image
def create_snellen_image(text, font_size):
    # Create a blank image with a white background
    img = Image.new('RGB', (400, 200), 'white')
    d = ImageDraw.Draw(img)

    # Use a system font (you may need to install a suitable one)
    try:
        font = ImageFont.truetype("arial.ttf", font_size)
    except IOError:
        font = ImageFont.truetype("Arial", font_size) # Fallback

    # Draw the text on the image
    text_width, text_height = d.textsize(text, font)
    x = (400 - text_width) / 2
    y = (200 - text_height) / 2
    d.text((x, y), text, fill="black", font=font)

    return img

class SnellenTestApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Snellen Test")

        self.test_letters = ["E", "FP", "TOZ", "LPED", "PECFD", "EDFCP"]
        self.current_test_index = 0
        self.font_sizes = [100, 75, 50, 40, 30, 20]

        self.setup_ui()
        self.show_next_test()

    def setup_ui(self):
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(pady=20)

        self.label = tk.Label(self.main_frame, text="What letters do you see?", font=("Arial", 16))
        self.label.pack()

        self.image_label = tk.Label(self.main_frame)
        self.image_label.pack(pady=10)

        self.entry = tk.Entry(self.main_frame)
        self.entry.pack(pady=5)
        self.entry.bind("<Return>", self.check_answer)

        self.result_label = tk.Label(self.main_frame, text="")
        self.result_label.pack(pady=10)

    def show_next_test(self):
        if self.current_test_index < len(self.test_letters):
            letters_to_show = self.test_letters[self.current_test_index]
            font_size = self.font_sizes[self.current_test_index]

            img = create_snellen_image(letters_to_show, font_size)
            self.tk_image = ImageTk.PhotoImage(img)
            self.image_label.config(image=self.tk_image)
            self.entry.delete(0, tk.END)
            self.result_label.config(text="")
        else:
            self.label.config(text="Test complete! Thank you.")
            self.image_label.pack_forget()
            self.entry.pack_forget()

    def check_answer(self, event=None):
        user_input = self.entry.get().strip().upper()
        correct_answer = self.test_letters[self.current_test_index].upper()

        if user_input == correct_answer:
            self.result_label.config(text="Correct!", fg="green")
            self.current_test_index += 1
            self.root.after(1000, self.show_next_test)  # Wait 1 second before next test
        else:
            self.result_label.config(text="Incorrect. Please try again.", fg="red")

if __name__ == "__main__":
    root = tk.Tk()
    app = SnellenTestApp(root)
    root.mainloop()
