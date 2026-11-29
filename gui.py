import customtkinter as ctk
from tkinter import filedialog
import threading
import os
import subprocess
import core

class ResolveAudioFixerApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Resolve Audio Fixer Pro")
        self.geometry("650x550")
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.selected_input_path = ""
        self.selected_output_path = ""

        # --- Layout ---
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Title
        self.label = ctk.CTkLabel(self, text="Resolve Audio Fixer", font=ctk.CTkFont(size=24, weight="bold"))
        self.label.grid(row=0, column=0, padx=20, pady=20)

        # Log area
        self.log_area = ctk.CTkTextbox(self, width=600, height=250, font=("Monospace", 12))
        self.log_area.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        self.log_area.configure(state="disabled")

        # Progress Bar
        self.progress_bar = ctk.CTkProgressBar(self, width=560)
        self.progress_bar.set(0)
        self.progress_bar.grid(row=2, column=0, padx=20, pady=10, sticky="ew")

        # Control buttons
        self.button_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.button_frame.grid(row=3, column=0, padx=20, pady=20, sticky="ew")
        self.button_frame.grid_columnconfigure((0, 1, 2), weight=1)

        # Button 1: Select Source Folder
        self.select_input_btn = ctk.CTkButton(self.button_frame, text="1. Select Source Folder", command=self.select_input_folder)
        self.select_input_btn.grid(row=0, column=0, padx=5, pady=10)

        # Button 2: Select Output Folder
        self.select_output_btn = ctk.CTkButton(self.button_frame, text="2. Select Output Folder", command=self.select_output_folder)
        self.select_output_btn.grid(row=0, column=1, padx=5, pady=10)

        # Button 3: Start
        self.start_btn = ctk.CTkButton(self.button_frame, text="Start Processing", command=self.start_process, state="disabled", fg_color="green", hover_color="#006400")
        self.start_btn.grid(row=0, column=2, padx=5, pady=10)

        # Button 4: Open Folder (visible after processing is complete)
        self.open_folder_btn = ctk.CTkButton(self, text="📂 Open Results Folder", command=self.open_result_folder, state="disabled", fg_color="gray")
        self.open_folder_btn.grid(row=4, column=0, padx=20, pady=10)

        self.last_output_dir = ""

    def log(self, message):
        self.log_area.configure(state="normal")
        self.log_area.insert("end", message + "\n")
        self.log_area.see("end")
        self.log_area.configure(state="disabled")

    def select_input_folder(self):
        path = filedialog.askdirectory(title="Select a Folder Containing Video Files")
        if path:
            self.selected_input_path = path
            self.log(f"📍 Source Folder: {path}")
            self.check_ready()

    def select_output_folder(self):
        path = filedialog.askdirectory(title="Select Where the Processed Files Should Be Saved")
        if path:
            self.selected_output_path = path
            self.log(f"📂 Output Folder: {path}")
            self.check_ready()

    def check_ready(self):
        if self.selected_input_path and self.selected_output_path:
            self.start_btn.configure(state="normal")

    def open_result_folder(self):
        if self.last_output_dir:
            # On Linux, xdg-open opens folders in the file manager
            subprocess.run(['xdg-open', self.last_output_dir])

    def start_process(self):
        self.start_btn.configure(state="disabled")
        self.select_input_btn.configure(state="disabled")
        self.select_output_btn.configure(state="disabled")
        self.open_folder_btn.configure(state="disabled")
        self.progress_bar.set(0)

        thread = threading.Thread(target=self.run_worker)
        thread.start()

    def run_worker(self):
        try:
            success, final_dir = core.process_directory(
                self.selected_input_path,
                self.selected_output_path,
                self.log_callback_wrapper,
                self.update_progress_wrapper
            )
            if success:
                self.last_output_dir = final_dir
                self.log("✨ All done!")
                self.open_folder_btn.configure(state="normal", fg_color="blue")
            else:
                self.log("⚠️ Processing was interrupted.")
        except Exception as e:
            self.log(f"💥 Critical error: {str(e)}")
        finally:
            self.start_btn.configure(state="normal")
            self.select_input_btn.configure(state="normal")
            self.select_output_btn.configure(state="normal")

    def update_progress_wrapper(self, value):
        self.after(0, lambda: self.progress_bar.set(value))

    def log_callback_wrapper(self, message):
        self.after(0, self.log, message)

if __name__ == "__main__":
    app = ResolveAudioFixerApp()
    app.mainloop()
