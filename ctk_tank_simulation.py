import customtkinter as ctk

# --- 1. ตั้งค่า Theme ---
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

# --- 2. กำหนดค่าคงที่ ---
TANK_WIDTH = 200
TANK_HEIGHT = 400
CANVAS_PADDING = 20

class WaterTankSimulation(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- 4. ตั้งค่าหน้าต่าง ---
        self.title("Digital Twin (Auto/Manual Mode)")
        self.geometry("400x650") # ขยายหน้าต่างสำหรับปุ่ม

        # --- 5. ตั้งค่าตัวแปรสถานะ ---
        self.water_level_percent = 50.0
        self.valve_open = False
        self.MIN_LEVEL = 20.0
        self.MAX_LEVEL = 90.0
        
        # *** [อัปเกรด] ตัวแปรใหม่สำหรับโหมด ***
        self.auto_mode = True # เริ่มต้นที่โหมด Auto

        # --- 6. สร้าง Widgets ---
        
        # --- [อัปเกรด] สร้าง Frame สำหรับโหมด Auto/Manual ---
        self.mode_frame = ctk.CTkFrame(self)
        self.mode_frame.pack(pady=10, padx=20, fill="x")
        
        self.mode_label = ctk.CTkLabel(
            self.mode_frame, 
            text="Mode: AUTO", 
            font=ctk.CTkFont(size=20, weight="bold")
        )
        self.mode_label.pack(side="left", padx=10, pady=10)

        # ปุ่มสลับโหมด
        self.switch_mode_button = ctk.CTkButton(
            self.mode_frame, 
            text="Switch to Manual", 
            command=self.toggle_mode
        )
        self.switch_mode_button.pack(side="right", padx=10, pady=10)

        # --- Frame แสดงสถานะ (เหมือนเดิม) ---
        self.status_frame = ctk.CTkFrame(self)
        self.status_frame.pack(pady=10, padx=20, fill="x")

        self.status_label = ctk.CTkLabel(
            self.status_frame, 
            text="Valve: CLOSED", 
            font=ctk.CTkFont(size=18)
        )
        self.status_label.pack(pady=(10, 5))
        
        self.level_label = ctk.CTkLabel(
            self.status_frame, 
            text="Level: 50.0%", 
            font=ctk.CTkFont(size=16)
        )
        self.level_label.pack(pady=(0, 10))

        # --- Canvas (เหมือนเดิม) ---
        self.canvas = ctk.CTkCanvas(self, width=TANK_WIDTH, height=TANK_HEIGHT, bg='white')
        self.canvas.pack(pady=10, padx=20)

        # --- [อัปเกรด] Frame สำหรับปุ่ม Manual ---
        self.manual_frame = ctk.CTkFrame(self)
        self.manual_frame.pack(pady=10, padx=20, fill="x")

        self.manual_open_button = ctk.CTkButton(
            self.manual_frame, 
            text="Manual Open", 
            command=self.manual_open_valve,
            state="disabled" # เริ่มต้นโดยการปิดปุ่มไว้
        )
        self.manual_open_button.pack(side="left", expand=True, padx=10, pady=10)

        self.manual_close_button = ctk.CTkButton(
            self.manual_frame, 
            text="Manual Close", 
            command=self.manual_close_valve,
            state="disabled" # เริ่มต้นโดยการปิดปุ่มไว้
        )
        self.manual_close_button.pack(side="right", expand=True, padx=10, pady=10)

        # --- 7. วาดถังและน้ำ (เหมือนเดิม) ---
        self.tank_rect = self.canvas.create_rectangle(
            CANVAS_PADDING, CANVAS_PADDING,
            TANK_WIDTH - CANVAS_PADDING, TANK_HEIGHT - CANVAS_PADDING,
            outline='black', width=2
        )
        self.water_level_rect = self.canvas.create_rectangle(
            CANVAS_PADDING, TANK_HEIGHT - CANVAS_PADDING,
            TANK_WIDTH - CANVAS_PADDING, TANK_HEIGHT - CANVAS_PADDING,
            fill='cyan', outline=''
        )

        # --- 8. สั่งให้ลูปหลักเริ่มทำงาน ---
        self.run_update_loop()

    # --- 9. [อัปเกรด] ฟังก์ชันสลับโหมด ---
    def toggle_mode(self):
        self.auto_mode = not self.auto_mode # สลับ True/False
        
        if self.auto_mode:
            self.mode_label.configure(text="Mode: AUTO")
            self.switch_mode_button.configure(text="Switch to Manual")
            # ปิดปุ่ม Manual
            self.manual_open_button.configure(state="disabled")
            self.manual_close_button.configure(state="disabled")
        else:
            self.mode_label.configure(text="Mode: MANUAL")
            self.switch_mode_button.configure(text="Switch to Auto")
            # เปิดปุ่ม Manual
            self.manual_open_button.configure(state="normal")
            self.manual_close_button.configure(state="normal")

    # --- [อัปเกรด] ฟังก์ชันสำหรับปุ่ม Manual ---
    def manual_open_valve(self):
        # สั่งเปิดวาล์วได้เฉพาะเมื่ออยู่ในโหมด Manual
        if not self.auto_mode:
            self.valve_open = True

    def manual_close_valve(self):
        # สั่งปิดวาล์วได้เฉพาะเมื่ออยู่ในโหมด Manual
        if not self.auto_mode:
            self.valve_open = False

    # --- 10. [อัปเกรด] Logic การควบคุม (เพิ่มเงื่อนไข) ---
    def control_logic(self):
        """ตรรกะควบคุมอัตโนมัติ (Controller Logic)"""
        
        # *** Logic นี้จะทำงานเฉพาะเมื่ออยู่ในโหมด AUTO เท่านั้น ***
        if self.auto_mode:
            if self.water_level_percent < self.MIN_LEVEL:
                self.valve_open = True
            elif self.water_level_percent > self.MAX_LEVEL:
                self.valve_open = False
        # (ถ้าอยู่ในโหมด Manual Logic ส่วนนี้จะถูกข้ามไป)
    
    # --- 11. Logic การจำลอง (เหมือนเดิม) ---
    def update_simulation(self):
        """จำลองการเปลี่ยนแปลงของระดับน้ำ"""
        if self.valve_open:
            self.water_level_percent += 2.0
        else:
            self.water_level_percent -= 0.5
        self.water_level_percent = max(0.0, min(100.0, self.water_level_percent))

    # --- 12. Logic อัปเดตหน้าจอ (เหมือนเดิม) ---
    def update_gui(self):
        """อัปเดตหน้าจอ GUI ตามสถานะปัจจุบัน"""
        valve_status_text = "Valve: OPEN" if self.valve_open else "Valve: CLOSED"
        self.status_label.configure(text=valve_status_text)
        
        level_text = f"Level: {self.water_level_percent:.1f}%"
        self.level_label.configure(text=level_text)
        
        tank_height_pixels = (TANK_HEIGHT - CANVAS_PADDING) - CANVAS_PADDING
        water_height_pixels = tank_height_pixels * (self.water_level_percent / 100.0)
        y1_water = (TANK_HEIGHT - CANVAS_PADDING) - water_height_pixels
        
        self.canvas.coords(
            self.water_level_rect,
            CANVAS_PADDING, y1_water,
            TANK_WIDTH - CANVAS_PADDING, TANK_HEIGHT - CANVAS_PADDING
        )

    # --- 13. ลูปการทำงานหลัก (เหมือนเดิม) ---
    def run_update_loop(self):
        self.control_logic()    # 1. คิด (ถ้าเป็น Auto)
        self.update_simulation()# 2. จำลอง
        self.update_gui()       # 3. แสดงผล
        self.after(100, self.run_update_loop)

# --- 14. ส่วนรันโปรแกรม ---
if __name__ == "__main__":
    app = WaterTankSimulation()
    app.mainloop()