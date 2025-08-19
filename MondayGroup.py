import tkinter as tk
import tkinter.font as tkfont

class CounterApp:
    def __init__(self, root):
        self.root = root
        self.setup_window()
        self.create_widgets()
        self.bind_keys()
        self.update_font_and_layout()

    def setup_window(self):
        """Sets up the main window and its properties."""
        self.root.title("Four Counters")
        self.root.configure(bg='black')
        self.root.state('zoomed') # Fullscreen for Windows/Linux
        self.root.bind("<Configure>", self.on_resize) # Call on_resize when window size changes

    def create_widgets(self):
        """Initializes all widgets with their respective properties."""
        self.title_text = "Fayetteville\nMonday Mens Small Group\n7:00 PM"
        self.counter_labels_text = {
            1: "Robot 1",
            2: "Robot 2",
            3: "Robot 3",
            4: "Robot 4"
        }
        self.counter_colors = {
            1: "red",
            2: "green",
            3: "blue",
            4: "yellow"
        }
        
        self.counters = {
            1: tk.IntVar(value=0),
            2: tk.IntVar(value=0),
            3: tk.IntVar(value=0),
            4: tk.IntVar(value=0)
        }
        
        self.title_label = tk.Label(self.root, text=self.title_text, fg="orange", bg="black")
        
        self.counter_labels = {}
        self.counter_values = {}
        for i in range(1, 5):
            self.counter_labels[i] = tk.Label(self.root, text=self.counter_labels_text[i], fg=self.counter_colors[i], bg="black")
            self.counter_values[i] = tk.Label(self.root, textvariable=self.counters[i], fg=self.counter_colors[i], bg="black")

    def bind_keys(self):
        """Binds keyboard presses to counter functions."""
        self.root.bind('1', lambda event: self.increment_counter(1))
        self.root.bind('2', lambda event: self.increment_counter(2))
        self.root.bind('3', lambda event: self.increment_counter(3))
        self.root.bind('4', lambda event: self.increment_counter(4))
        self.root.bind('r', lambda event: self.reset_counters())

    def on_resize(self, event):
        """Adjusts font size and widget positions when the window is resized."""
        self.update_font_and_layout()

    def update_font_and_layout(self):
        """Calculates and updates font sizes and widget placement."""
        # Get current window dimensions
        window_width = self.root.winfo_width()
        window_height = self.root.winfo_height()
        
        # Calculate dynamic font sizes
        title_font_size = int(window_height * 0.08)
        counter_label_font_size = int(window_height * 0.05)
        counter_value_font_size = int(window_height * 0.1)

        title_font = tkfont.Font(size=title_font_size, weight="bold")
        counter_label_font = tkfont.Font(size=counter_label_font_size, weight="bold")
        counter_value_font = tkfont.Font(size=counter_value_font_size, weight="bold")
        
        # Apply fonts to labels
        self.title_label.configure(font=title_font)
        for i in range(1, 5):
            self.counter_labels[i].configure(font=counter_label_font)
            self.counter_values[i].configure(font=counter_value_font)

        # Use grid to place widgets
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_rowconfigure(1, weight=1)
        
        # Place title in the center
        self.title_label.grid(row=0, column=0, columnspan=2, pady=(window_height * 0.1, 0))
        
        # Place counters in corners
        self.counter_labels[1].grid(row=0, column=0, sticky='nw', padx=50, pady=50)
        self.counter_values[1].grid(row=0, column=0, sticky='sw', padx=50, pady=50)
        
        self.counter_labels[2].grid(row=0, column=1, sticky='ne', padx=50, pady=50)
        self.counter_values[2].grid(row=0, column=1, sticky='se', padx=50, pady=50)
        
        self.counter_labels[3].grid(row=1, column=0, sticky='nw', padx=50, pady=50)
        self.counter_values[3].grid(row=1, column=0, sticky='sw', padx=50, pady=50)

        self.counter_labels[4].grid(row=1, column=1, sticky='ne', padx=50, pady=50)
        self.counter_values[4].grid(row=1, column=1, sticky='se', padx=50, pady=50)

    def increment_counter(self, counter_id):
        """Increments the specified counter by one."""
        current_value = self.counters[counter_id].get()
        self.counters[counter_id].set(current_value + 1)
        
    def reset_counters(self):
        """Resets all counters to zero."""
        for counter in self.counters.values():
            counter.set(0)

if __name__ == "__main__":
    root = tk.Tk()
    app = CounterApp(root)
    root.mainloop()