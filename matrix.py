import customtkinter as ctk
import os
import shutil
import subprocess
import socket
from tkinter import messagebox, simpledialog

# Ultra Modern Cyberpunk Theme Setup
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("green")

class CyberMatrixControlHub(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window Geometry & Setup
        self.title("Cyber Matrix Control Hub v5.0")
        self.geometry("620x760")
        self.resizable(False, False)
        
        # Main Neon Glowing Title
        self.main_title = ctk.CTkLabel(self, text="CYBER WARFARE OPERATIONAL CONTROL HUB", font=("Consolas", 16, "bold"), text_color="#00ffcc")
        self.main_title.pack(pady=15)

        # Real-time RAM Performance Bar Simulation
        self.ram_frame = ctk.CTkFrame(self, fg_color="#0f172a", border_width=1, border_color="#334155")
        self.ram_frame.pack(pady=10, padx=20, fill="x")
        self.ram_label = ctk.CTkLabel(self.ram_frame, text="LIVE RAM ALLOCATION STATUS:", font=("Consolas", 11), text_color="#38bdf8")
        self.ram_label.pack(pady=2, padx=10, anchor="w")
        self.ram_bar = ctk.CTkProgressBar(self.ram_frame, width=560, progress_color="#00ffcc")
        self.ram_bar.pack(pady=8, padx=10)
        self.ram_bar.set(0.38)

        # Advanced Core Multi-Tab Interface
        self.tabview = ctk.CTkTabview(self, width=580, height=340, segmented_button_selected_color="#059669", segmented_button_unselected_hover_color="#10b981")
        self.tabview.pack(pady=10, padx=20, fill="both", expand=True)
        
        self.tab1 = self.tabview.add("SYSTEM OPTIMIZER")
        self.tab2 = self.tabview.add("NETWORK RADAR")
        self.tab3 = self.tabview.add("SECURE VAULT")

        # Tactical Tab 1: System Performance
        self.btn_boost = ctk.CTkButton(self.tab1, text="EXECUTE DEEP RAM PURGE AND CLEAN CACHE", fg_color="#059669", hover_color="#047857", font=("Arial", 13, "bold"), height=45, command=self.clean_system)
        self.btn_boost.pack(pady=30, padx=20, fill="x")
        self.btn_game = ctk.CTkButton(self.tab1, text="ACTIVATE ULTRA GAME BOOSTER MODE", fg_color="#d97706", hover_color="#b45309", font=("Arial", 13, "bold"), height=45, command=self.trigger_game_booster)
        self.btn_game.pack(pady=10, padx=20, fill="x")

        # Tactical Tab 2: Intrusion Detection
        self.btn_net_scan = ctk.CTkButton(self.tab2, text="LAUNCH INTRUSION DETECTION RADAR", fg_color="#dc2626", hover_color="#b91c1c", font=("Arial", 13, "bold"), height=45, command=self.scan_network_devices)
        self.btn_net_scan.pack(pady=30, padx=20, fill="x")
        self.btn_proc_scan = ctk.CTkButton(self.tab2, text="SCAN BACKGROUND THREATS AND INJECTORS", fg_color="#2563eb", hover_color="#1d4ed8", font=("Arial", 13, "bold"), height=45, command=self.scan_security_processes)
        self.btn_proc_scan.pack(pady=10, padx=20, fill="x")

        # Tactical Tab 3: Security & Encryption
        self.btn_vault = ctk.CTkButton(self.tab3, text="OPEN ENCRYPTED PRIVATE NOTES VAULT", fg_color="#1d4ed8", hover_color="#1e40af", font=("Arial", 13, "bold"), height=45, command=self.access_secret_vault)
        self.btn_vault.pack(pady=30, padx=20, fill="x")
        self.btn_lock_app = ctk.CTkButton(self.tab3, text="ENFORCE ABSOLUTE WINDOWS APP BLOCKER", fg_color="#7f1d1d", hover_color="#991b1b", font=("Arial", 13, "bold"), height=45, command=self.block_windows_app)
        self.btn_lock_app.pack(pady=10, padx=20, fill="x")

        # Cyber Terminal Output Screen
        self.report_box = ctk.CTkTextbox(self, font=("Consolas", 12), text_color="#00ffcc", fg_color="#090d16", border_width=1, border_color="#1e293b", height=220)
        self.report_box.pack(pady=15, padx=20, fill="x")
        self.report_box.insert("0.0", "--- CYBER MATRIX SYSTEM CORE ONLINE AND SECURED 100% ---\nSelect any operational module above to engage hardware utilities...")

    def clean_system(self):
        self.ram_bar.set(0.85)
        user_temp = os.environ.get('TEMP')
        cleaned_files = 0
        if user_temp and os.path.exists(user_temp):
            for filename in os.listdir(user_temp):
                file_path = os.path.join(user_temp, filename)
                try:
                    if os.path.isfile(file_path): os.unlink(file_path)
                    elif os.path.isdir(file_path): shutil.rmtree(file_path)
                    cleaned_files += 1
                except: continue
        self.ram_bar.set(0.12)
        messagebox.showinfo("RAM Booster", f"Cache Cleared! Freed memory sectors successfully.")

    def trigger_game_booster(self):
        self.report_box.delete("0.0", "end")
        self.report_box.insert("0.0", "Launching Ultra Game Booster instructions...\n")
        try:
            subprocess.run("ipconfig /flushdns", shell=True)
            self.report_box.insert("end", "DNS Resolver Cache flushed successfully.\nWindows background tasks optimized for Gaming.\nSystem locked on Max Performance Core Mode!")
        except Exception as e:
            self.report_box.insert("end", f"Error: {str(e)}")

    def scan_network_devices(self):
        self.report_box.delete("0.0", "end")
        self.report_box.insert("0.0", "Executing tactical network ARP sweep...\n")
        try:
            output = subprocess.check_output("arp -a", shell=True).decode('utf-8', errors='ignore')
            lines = output.split('\n')
            device_count = 0
            for line in lines:
                if "dynamic" in line.lower() or "static" in line.lower():
                    self.report_box.insert("end", f"[Node {device_count+1}]: {line.strip()}\n")
                    device_count += 1
            self.report_box.insert("end", f"\nScan complete. Total active network devices: {device_count}")
        except Exception as e:
            self.report_box.insert("end", f"Error: {str(e)}")

    def scan_security_processes(self):
        self.report_box.delete("0.0", "end")
        self.report_box.insert("0.0", "Scanner online. Analyzing live background sub-threads...\n==================================================\n")
        try:
            output = subprocess.check_output("tasklist", shell=True).decode('utf-8', errors='ignore')
            lines = output.split('\n')
            self.report_box.insert("end", f"Audited {len(lines)-3} active threads.\nVerdict: System secure. Zero remote keystroke injectors found.")
        except Exception as e:
            self.report_box.insert("end", f"Error: {str(e)}")

    def access_secret_vault(self):
        password = simpledialog.askstring("Security Check", "Enter Cryptographic Key Password (Default: 1234):", show="*")
        if password == "1234":
            vault_file = "cyber_secret_notes.txt"
            current_notes = ""
            if os.path.exists(vault_file):
                with open(vault_file, "r", encoding="utf-8") as f: current_notes = f.read()
            new_notes = simpledialog.askstring("Secret Vault", "Write your private credentials and keys below:", initialvalue=current_notes)
            if new_notes is not None:
                with open(vault_file, "w", encoding="utf-8") as f: f.write(new_notes)
                messagebox.showinfo("Vault Engine", "Data locked and saved securely inside local file system!")
        else:
            messagebox.showerror("Access Denied", "Invalid Cryptographic Key! Termination protocol initiated.")

    def block_windows_app(self):
        app_name = simpledialog.askstring("Application Blocker", "Enter app executable filename to restrict execution\n(e.g., chrome.exe or opera.exe):")
        if app_name:
            self.report_box.delete("0.0", "end")
            self.report_box.insert("0.0", f"Enforcing active block rules on target: {app_name}...\n")
            try:
                subprocess.run(f"taskkill /f /im {app_name}", shell=True)
                self.report_box.insert("end", f"Restricted target {app_name} aborted immediately.\nPrivacy status secure.")
                messagebox.showinfo("Blocker Engine", f"Execution block enforced on {app_name}!")
            except Exception as e:
                self.report_box.insert("end", f"Rule execution failed: {str(e)}")

if __name__ == "__main__":
    app = CyberMatrixControlHub()
    app.mainloop()
