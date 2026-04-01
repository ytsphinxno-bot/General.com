import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk  # pip install pillow

class EduardoApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Mabait ba si Eduardo?")
        self.root.geometry("800x600")
        self.root.configure(bg='#667eea')
        
        self.oo_size = 20
        self.hindi_visible = True
        self.game_active = True
        
        # Load Eduardo photo
        try:
            self.eduardo_img = Image.open("eduardo.jpg")  # ← ILAGAY MO RITO YUNG PHOTO!
            self.eduardo_img = self.eduardo_img.resize((250, 250), Image.Resampling.LANCZOS)
            self.eduardo_photo = ImageTk.PhotoImage(self.eduardo_img)
        except:
            # Fallback emoji kung walang photo
            self.eduardo_photo = None
        
        self.setup_ui()
    
    def setup_ui(self):
        self.title_label = tk.Label(
            self.root, text="Mabait ba si Eduardo?", 
            font=('Arial', 32, 'bold'), fg='white', bg='#667eea'
        )
        self.title_label.pack(pady=50)
        
        self.button_frame = tk.Frame(self.root, bg='#667eea')
        self.button_frame.pack(pady=50)
        
        self.oo_btn = tk.Button(
            self.button_frame, text="Oo", font=('Arial', self.oo_size, 'bold'),
            bg='#ff6b6b', fg='white', activebackground='#ff5252', relief='flat',
            padx=50, pady=20, command=self.choose_oo
        )
        self.oo_btn.pack(pady=20)
        
        self.hindi_btn = tk.Button(
            self.button_frame, text="Hindi", font=('Arial', 24, 'bold'),
            bg='#4ecdc4', fg='white', activebackground='#26a69a', relief='flat',
            padx=50, pady=20, command=self.choose_hindi
        )
        self.hindi_btn.pack(pady=20)
    
    def choose_oo(self):
        if not self.game_active: return
        
        self.game_active = False
        
        # SUCCESS SCREEN WITH PICTURE! 🎉
        success_window = tk.Toplevel(self.root)
        success_window.geometry("500x700")
        success_window.configure(bg='#56ab2f')
        success_window.title("🎉 EDUARDO WINS! 🎉")
        
        # Success text
        success_label = tk.Label(
            success_window,
            text="✅ TAMA KA!\nMabait talaga si Eduardo!\n🥰🥰🥰",
            font=('Arial', 24, 'bold'),
            fg='white',
            bg='#56ab2f'
        )
        success_label.pack(pady=30)
        
        # EDUARDO PICTURE! 📸
        if self.eduardo_photo:
            eduardo_label = tk.Label(
                success_window,
                image=self.eduardo_photo,
                bg='#56ab2f'
            )
            eduardo_label.pack(pady=20)
        else:
            # Emoji fallback
            emoji_label = tk.Label(
                success_window,
                text="😎👨‍💻✨🥰",
                font=('Arial', 100),
                bg='#56ab2f',
                fg='white'
            )
            emoji_label.pack(pady=20)
        
        # Restart button
        restart_btn = tk.Button(
            success_window, text="🎮 Maglaro ulit!", font=('Arial', 18, 'bold'),
            bg='white', fg='#56ab2f', padx=30, pady=15,
            command=lambda: [success_window.destroy(), self.restart_game()]
        )
        restart_btn.pack(pady=30)
    
    def choose_hindi(self):
        if not self.game_active or not self.hindi_visible: return
        
        self.oo_size += 8
        self.hindi_visible = False
        
        self.oo_btn.config(font=('Arial', self.oo_size, 'bold'))
        self.hindi_btn.pack_forget()
        self.button_frame.pack_forget()
        self.oo_btn.pack(expand=True)
        
        self.root.after(1500, self.reset_buttons)
    
    def reset_buttons(self):
        if self.game_active:
            self.hindi_visible = True
            self.oo_size = max(20, self.oo_size - 4)
            
            self.button_frame.pack(pady=50)
            self.hindi_btn.pack(pady=20)
            self.oo_btn.pack_forget()
            self.oo_btn.pack(pady=20)
            self.oo_btn.config(font=('Arial', self.oo_size, 'bold'))
    
    def restart_game(self):
        self.game_active = True
        self.oo_size = 20
        self.hindi_visible = True
        
        self.title_label.pack(pady=50)
        self.button_frame.pack(pady=50)
        self.oo_btn.pack(pady=20)
        self.oo_btn.config(font=('Arial', self.oo_size, 'bold'))
        self.hindi_btn.pack(pady=20)
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = EduardoApp()
    app.run()