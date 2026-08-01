"""
Text Line Remover Pro
Developer: Jonathan Miranda
Version: 1.0.0
Description: A professional text processing tool for removing lines containing specific text patterns.
License: MIT
"""

import tkinter as tk
from tkinter import scrolledtext, messagebox, filedialog, ttk
import re
import json
import os
from pathlib import Path


class TextLineRemoverApp:
    """Professional text line removal application with advanced features.
    
    Developer: Jonathan Miranda
    """
    
    def __init__(self, root):
        self.root = root
        self.root.title("Text Line Remover Pro")
        self.root.geometry("900x700")
        self.root.minsize(700, 500)

        # Application state
        self.history = []
        self.history_index = -1
        self.config_file = Path.home() / ".textremover_config.json"

        # Load saved preferences
        self.load_config()

        # Create UI
        self.create_menu()
        self.create_widgets()
        self.create_status_bar()

        # Bind keyboard shortcuts
        self.bind_shortcuts()

    def create_menu(self):
        """Create application menu bar."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Open Text File...", command=self.open_file, accelerator="Ctrl+O")
        file_menu.add_command(label="Save Output...", command=self.save_output, accelerator="Ctrl+S")
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)

        # Edit menu
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Undo", command=self.undo, accelerator="Ctrl+Z")
        edit_menu.add_command(label="Redo", command=self.redo, accelerator="Ctrl+Y")
        edit_menu.add_separator()
        edit_menu.add_command(label="Clear Input", command=self.clear_input)
        edit_menu.add_command(label="Clear Output", command=self.clear_output)
        edit_menu.add_command(label="Copy Output to Clipboard", command=self.copy_to_clipboard, accelerator="Ctrl+C")

        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)

    def create_widgets(self):
        """Create main application widgets."""
        # Main container with padding
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Input section
        input_label = ttk.Label(main_frame, text="Input Text:", font=("Arial", 11, "bold"))
        input_label.pack(anchor="w", pady=(0, 5))

        input_frame = ttk.Frame(main_frame)
        input_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        self.input_text = scrolledtext.ScrolledText(
            input_frame, 
            height=10, 
            wrap=tk.WORD,
            font=("Consolas", 10)
        )
        self.input_text.pack(fill=tk.BOTH, expand=True)

        # Control panel
        control_frame = ttk.LabelFrame(main_frame, text="Removal Options", padding="10")
        control_frame.pack(fill=tk.X, pady=10)

        # Removal mode selector
        self.remove_mode = tk.StringVar(value="line")

        self.mode_frame = ttk.Frame(control_frame)
        self.mode_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(self.mode_frame, text="Mode:", font=("Arial", 10)).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Radiobutton(
            self.mode_frame,
            text="Remove matching lines",
            variable=self.remove_mode,
            value="line",
            command=self.on_mode_change
        ).pack(side=tk.LEFT, padx=(0, 15))
        ttk.Radiobutton(
            self.mode_frame,
            text="Remove matching blocks (paragraphs)",
            variable=self.remove_mode,
            value="block",
            command=self.on_mode_change
        ).pack(side=tk.LEFT)

        # Line-mode search entry
        self.entry_frame = ttk.Frame(control_frame)
        self.entry_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(self.entry_frame, text="Text to remove:", font=("Arial", 10)).pack(side=tk.LEFT, padx=(0, 10))
        self.remove_entry = ttk.Entry(self.entry_frame, font=("Arial", 10))
        self.remove_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

        # Block-mode paste area (hidden until block mode is selected)
        self.block_frame = ttk.Frame(control_frame)

        ttk.Label(
            self.block_frame,
            text="Block / paragraph to remove (paste the whole block; blocks are separated by blank lines):",
            font=("Arial", 10)
        ).pack(anchor="w", pady=(0, 5))
        self.remove_block_text = scrolledtext.ScrolledText(
            self.block_frame,
            height=5,
            wrap=tk.WORD,
            font=("Consolas", 10)
        )
        self.remove_block_text.pack(fill=tk.X, expand=True)

        # Options
        options_frame = ttk.Frame(control_frame)
        options_frame.pack(fill=tk.X)

        self.case_sensitive = tk.BooleanVar(value=False)
        self.regex_enabled = tk.BooleanVar(value=False)

        ttk.Checkbutton(
            options_frame,
            text="Case sensitive",
            variable=self.case_sensitive
        ).pack(side=tk.LEFT, padx=(0, 20))

        self.regex_checkbox = ttk.Checkbutton(
            options_frame,
            text="Use regex",
            variable=self.regex_enabled
        )
        self.regex_checkbox.pack(side=tk.LEFT, padx=(0, 20))

        # Action buttons
        button_frame = ttk.Frame(control_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))

        self.remove_btn = ttk.Button(
            button_frame,
            text="Remove Matching Lines",
            command=self.remove_text
        )
        self.remove_btn.pack(side=tk.LEFT, padx=(0, 10))


        ttk.Button(
            button_frame, 
            text="Clear All", 
            command=self.clear_all
        ).pack(side=tk.LEFT)

        # Output section
        output_label_frame = ttk.Frame(main_frame)
        output_label_frame.pack(fill=tk.X, pady=(0, 5))

        ttk.Label(
            output_label_frame, 
            text="Output Text:", 
            font=("Arial", 11, "bold")
        ).pack(side=tk.LEFT)

        self.stats_label = ttk.Label(
            output_label_frame, 
            text="", 
            font=("Arial", 9),
            foreground="gray"
        )
        self.stats_label.pack(side=tk.LEFT, padx=(10, 0))

        output_frame = ttk.Frame(main_frame)
        output_frame.pack(fill=tk.BOTH, expand=True)

        self.output_text = scrolledtext.ScrolledText(
            output_frame, 
            height=10, 
            wrap=tk.WORD,
            font=("Consolas", 10)
        )
        self.output_text.pack(fill=tk.BOTH, expand=True)

        # Copy button below output
        copy_frame = ttk.Frame(main_frame)
        copy_frame.pack(fill=tk.X, pady=(5, 0))

        ttk.Button(
            copy_frame, 
            text="Copy to Clipboard", 
            command=self.copy_to_clipboard
        ).pack(side=tk.RIGHT)

    def create_status_bar(self):
        """Create status bar at bottom of window."""
        self.status_bar = ttk.Label(
            self.root, 
            text="Ready", 
            relief=tk.SUNKEN, 
            anchor=tk.W,
            padding=(5, 2)
        )
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def bind_shortcuts(self):
        """Bind keyboard shortcuts."""
        self.root.bind('<Control-o>', lambda e: self.open_file())
        self.root.bind('<Control-s>', lambda e: self.save_output())
        self.root.bind('<Control-z>', lambda e: self.undo())
        self.root.bind('<Control-y>', lambda e: self.redo())
        self.root.bind('<Return>', lambda e: self.remove_text() if self.remove_entry.get() else None)
        self.remove_entry.bind('<Return>', lambda e: self.remove_text())

    def on_mode_change(self):
        """Swap the input widget and button label to match the selected mode."""
        if self.remove_mode.get() == "block":
            self.entry_frame.pack_forget()
            self.block_frame.pack(fill=tk.X, pady=(0, 10), after=self.mode_frame)
            self.remove_btn.config(text="Remove Matching Blocks")
            # Regex is not applied in block mode
            self.regex_checkbox.state(["disabled"])
        else:
            self.block_frame.pack_forget()
            self.entry_frame.pack(fill=tk.X, pady=(0, 10), after=self.mode_frame)
            self.remove_btn.config(text="Remove Matching Lines")
            self.regex_checkbox.state(["!disabled"])

    def remove_text(self):
        """Remove lines or blocks matching the specified text."""
        try:
            full_text = self.input_text.get("1.0", tk.END).strip()

            if not full_text:
                self.update_status("No input text to process", "warning")
                return

            if self.remove_mode.get() == "block":
                self.remove_blocks(full_text)
            else:
                self.remove_lines(full_text)

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
            self.update_status("Error processing text", "error")

    def remove_lines(self, full_text):
        """Remove lines containing the specified text."""
        to_remove = self.remove_entry.get().strip()

        if not to_remove:
            messagebox.showwarning("Warning", "Please enter text to remove.")
            return

        # Save current state for undo
        current_output = self.output_text.get("1.0", tk.END).strip()
        self.save_history(current_output)

        # Process text
        lines = full_text.splitlines()
        original_count = len(lines)

        if self.regex_enabled.get():
            # Use regex matching
            try:
                if self.case_sensitive.get():
                    pattern = re.compile(to_remove)
                else:
                    pattern = re.compile(to_remove, re.IGNORECASE)
                filtered_lines = [line for line in lines if not pattern.search(line)]
            except re.error as e:
                messagebox.showerror("Regex Error", f"Invalid regex pattern: {e}")
                return
        else:
            # Simple string matching
            if self.case_sensitive.get():
                filtered_lines = [line for line in lines if to_remove not in line]
            else:
                to_remove_lower = to_remove.lower()
                filtered_lines = [line for line in lines if to_remove_lower not in line.lower()]

        new_text = '\n'.join(filtered_lines)
        removed_count = original_count - len(filtered_lines)

        # Update output
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", new_text)

        # Update statistics
        self.stats_label.config(
            text=f"({len(filtered_lines)} lines remaining, {removed_count} removed)"
        )

        self.update_status(f"Removed {removed_count} line(s)", "success")

    def remove_blocks(self, full_text):
        """Remove every block/paragraph that matches the pasted block.

        Blocks are separated by one or more blank lines. A block matches when
        its trimmed contents equal the trimmed contents of the pasted block.
        """
        to_remove = self.remove_block_text.get("1.0", tk.END).strip()

        if not to_remove:
            messagebox.showwarning("Warning", "Please paste the block/paragraph to remove.")
            return

        # Save current state for undo
        current_output = self.output_text.get("1.0", tk.END).strip()
        self.save_history(current_output)

        # Split the input into blocks on runs of blank lines.
        blocks = re.split(r'\n[ \t]*\n', full_text)
        original_count = len(blocks)

        target = to_remove
        if not self.case_sensitive.get():
            target = target.lower()

        kept = []
        for block in blocks:
            compare = block.strip()
            if not self.case_sensitive.get():
                compare = compare.lower()
            if compare == target:
                continue
            kept.append(block.strip())

        new_text = '\n\n'.join(kept)
        removed_count = original_count - len(kept)

        # Update output
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", new_text)

        # Update statistics
        self.stats_label.config(
            text=f"({len(kept)} blocks remaining, {removed_count} removed)"
        )

        self.update_status(f"Removed {removed_count} block(s)", "success")

    def save_history(self, output_text):
        """Save output state for undo/redo functionality."""
        # Remove any states after current index
        self.history = self.history[:self.history_index + 1]
        self.history.append(output_text)
        self.history_index += 1

        # Limit history size
        if len(self.history) > 50:
            self.history.pop(0)
            self.history_index -= 1

    def undo(self):
        """Undo last operation."""
        if self.history_index > 0:
            self.history_index -= 1
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", self.history[self.history_index])
            self.update_status("Undo successful", "success")
        else:
            self.update_status("Nothing to undo", "warning")

    def redo(self):
        """Redo last undone operation."""
        if self.history_index < len(self.history) - 1:
            self.history_index += 1
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", self.history[self.history_index])
            self.update_status("Redo successful", "success")
        else:
            self.update_status("Nothing to redo", "warning")

    def open_file(self):
        """Open and load a text file into the input area."""
        try:
            filename = filedialog.askopenfilename(
                title="Open Text File",
                filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
            )
            if filename:
                with open(filename, 'r', encoding='utf-8') as file:
                    content = file.read()
                    self.input_text.delete("1.0", tk.END)
                    self.input_text.insert("1.0", content)
                    self.update_status(f"Loaded: {os.path.basename(filename)}", "success")
        except Exception as e:
            messagebox.showerror("Error", f"Could not open file: {str(e)}")

    def save_output(self):
        """Save the output text to a file."""
        try:
            output_content = self.output_text.get("1.0", tk.END).strip()
            if not output_content:
                messagebox.showwarning("Warning", "No output to save.")
                return

            filename = filedialog.asksaveasfilename(
                title="Save Output",
                defaultextension=".txt",
                filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
            )
            if filename:
                with open(filename, 'w', encoding='utf-8') as file:
                    file.write(output_content)
                    self.update_status(f"Saved: {os.path.basename(filename)}", "success")
        except Exception as e:
            messagebox.showerror("Error", f"Could not save file: {str(e)}")

    def copy_to_clipboard(self):
        """Copy output text to clipboard."""
        try:
            output_content = self.output_text.get("1.0", tk.END).strip()
            if not output_content:
                messagebox.showinfo("Info", "No output to copy.")
                return

            self.root.clipboard_clear()
            self.root.clipboard_append(output_content)
            self.update_status("Copied to clipboard", "success")
        except Exception as e:
            messagebox.showerror("Error", f"Could not copy to clipboard: {str(e)}")

    def clear_input(self):
        """Clear the input text area."""
        self.input_text.delete("1.0", tk.END)
        self.update_status("Input cleared", "success")

    def clear_output(self):
        """Clear the output text area."""
        self.output_text.delete("1.0", tk.END)
        self.stats_label.config(text="")
        self.update_status("Output cleared", "success")

    def clear_all(self):
        """Clear both input and output areas."""
        self.clear_input()
        self.clear_output()
        self.remove_entry.delete(0, tk.END)
        self.history = []
        self.history_index = -1

    def update_status(self, message, status_type="info"):
        """Update status bar with message."""
        self.status_bar.config(text=message)

    def show_about(self):
        """Show about dialog."""
        about_text = """Text Line Remover Pro
Version 1.0
Developer: Jonathan Miranda

A professional text processing tool for removing lines 
containing specific text patterns.

Features:
• Remove matching lines
• Remove matching blocks / paragraphs
• Case-sensitive and case-insensitive matching
• Regular expression support
• Undo/Redo functionality
• File import/export
• Keyboard shortcuts

Created with Python and Tkinter"""

        messagebox.showinfo("About", about_text)

    def load_config(self):
        """Load saved configuration."""
        try:
            if self.config_file.exists():
                with open(self.config_file, 'r') as f:
                    config = json.load(f)
                    if 'geometry' in config:
                        self.root.geometry(config['geometry'])
        except Exception:
            pass

    def save_config(self):
        """Save current configuration."""
        try:
            config = {
                'geometry': self.root.geometry()
            }
            with open(self.config_file, 'w') as f:
                json.dump(config, f)
        except Exception:
            pass

    def on_closing(self):
        """Handle window closing event."""
        self.save_config()
        self.root.destroy()


def main():
    """Main application entry point."""
    root = tk.Tk()
    app = TextLineRemoverApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()


if __name__ == "__main__":
    main()
