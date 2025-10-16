import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

class AtwoodCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Atwood Aleti Hesaplama Araci")
        self.root.geometry("900x700")
        
        self.m1 = tk.DoubleVar(value=30)
        self.m2 = tk.DoubleVar(value=50)
        self.g = 9.80
        self.y_values = []
        self.t_values = []
        
        self.create_widgets()
        
    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        mass_frame = ttk.LabelFrame(main_frame, text="Kutle Degerleri", padding="5")
        mass_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(mass_frame, text="m1 (hafif kutle - g):").grid(row=0, column=0, sticky=tk.W)
        ttk.Entry(mass_frame, textvariable=self.m1, width=10).grid(row=0, column=1, padx=5)
        
        ttk.Label(mass_frame, text="m2 (agir kutle - g):").grid(row=1, column=0, sticky=tk.W)
        ttk.Entry(mass_frame, textvariable=self.m2, width=10).grid(row=1, column=1, padx=5)
        
        data_frame = ttk.LabelFrame(main_frame, text="Deneysel Veri Girisi (MS olarak girin)", padding="5")
        data_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(data_frame, text="Mesafe (cm):").grid(row=0, column=0, sticky=tk.W)
        self.y_cm_entry = ttk.Entry(data_frame, width=10)
        self.y_cm_entry.grid(row=0, column=1, padx=5)
        ttk.Label(data_frame, text="cm").grid(row=0, column=2, sticky=tk.W)
        
        ttk.Label(data_frame, text="Zamanlar (ms) (virgulle ayirin):").grid(row=1, column=0, sticky=tk.W)
        self.t_ms_entry = ttk.Entry(data_frame, width=40)
        self.t_ms_entry.grid(row=1, column=1, columnspan=2, padx=5, sticky=(tk.W, tk.E))
        
        ttk.Button(data_frame, text="Veri Ekle", command=self.add_data).grid(row=2, column=0, columnspan=3, pady=5)
        
        calc_frame = ttk.Frame(main_frame)
        calc_frame.grid(row=2, column=0, columnspan=2, pady=10)
        
        ttk.Button(calc_frame, text="Hesapla", command=self.calculate).pack(side=tk.LEFT, padx=5)
        ttk.Button(calc_frame, text="Grafik Ciz", command=self.plot_graph).pack(side=tk.LEFT, padx=5)
        ttk.Button(calc_frame, text="Temizle", command=self.clear_data).pack(side=tk.LEFT, padx=5)
        ttk.Button(calc_frame, text="Ornek Veri", command=self.load_sample_data).pack(side=tk.LEFT, padx=5)
        
        results_frame = ttk.LabelFrame(main_frame, text="Hesaplama Sonuclari", padding="5")
        results_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        self.results_text = tk.Text(results_frame, height=20, width=70)
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        scrollbar = ttk.Scrollbar(results_frame, orient="vertical", command=self.results_text.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.results_text.configure(yscrollcommand=scrollbar.set)
        
        table_frame = ttk.LabelFrame(main_frame, text="Girilen Veriler", padding="5")
        table_frame.grid(row=0, column=2, rowspan=4, sticky=(tk.W, tk.E, tk.N, tk.S), padx=10)
        
        columns = ("Mesafe (cm)", "Zamanlar (ms)", "Ort. Zaman (ms)", "Ort. Zaman (s)")
        self.data_table = ttk.Treeview(table_frame, columns=columns, show="headings", height=20)
        
        for col in columns:
            self.data_table.heading(col, text=col)
            self.data_table.column(col, width=120)
        
        self.data_table.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.columnconfigure(2, weight=1)
        main_frame.rowconfigure(3, weight=1)
        data_frame.columnconfigure(1, weight=1)
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)
        table_frame.rowconfigure(0, weight=1)
        
    def add_data(self):
        try:
            y_cm = float(self.y_cm_entry.get())
            y_m = y_cm / 100
            
            t_str = self.t_ms_entry.get()
            t_ms_list = [float(t.strip()) for t in t_str.split(",")]
            
            if len(t_ms_list) == 0:
                messagebox.showerror("Hata", "En az bir zaman degeri giriniz.")
                return
            
            avg_t_ms = sum(t_ms_list) / len(t_ms_list)
            avg_t_s = avg_t_ms / 1000
            
            self.y_values.append(y_m)
            self.t_values.append(t_ms_list)
            
            self.data_table.insert("", "end", values=(
                f"{y_cm:.1f}", 
                ", ".join(f"{t:.1f}" for t in t_ms_list), 
                f"{avg_t_ms:.1f}",
                f"{avg_t_s:.3f}"
            ))
            
            self.y_cm_entry.delete(0, tk.END)
            self.t_ms_entry.delete(0, tk.END)
            
        except ValueError:
            messagebox.showerror("Hata", "Gecersiz veri formati. Lutfen sayisal degerler giriniz.")
    
    def calculate(self):
        if len(self.y_values) == 0:
            messagebox.showerror("Hata", "Hesaplama yapmak icin en az bir veri seti giriniz.")
            return
        
        m1_kg = self.m1.get() / 1000
        m2_kg = self.m2.get() / 1000
        
        a_theoretical = self.g * (m2_kg - m1_kg) / (m1_kg + m2_kg)
        
        results = "ATWOOD ALETI DENEYI HESAPLAMA SONUCLARI\n"
        results += "=" * 60 + "\n\n"
        
        results += f"Kutle Degerleri:\n"
        results += f"  m1 = {self.m1.get():.1f} g = {m1_kg:.4f} kg\n"
        results += f"  m2 = {self.m2.get():.1f} g = {m2_kg:.4f} kg\n\n"
        
        results += f"Teorik Ivme:\n"
        results += f"  a_teorik = g * (m2 - m1) / (m1 + m2)\n"
        results += f"  a_teorik = {self.g:.2f} * ({m2_kg:.4f} - {m1_kg:.4f}) / ({m1_kg:.4f} + {m2_kg:.4f})\n"
        results += f"  a_teorik = {a_theoretical:.4f} m/s²\n\n"
        
        results += "DENEYSEL SONUCLAR:\n"
        results += "-" * 40 + "\n"
        
        total_error = 0
        error_count = 0
        
        for i, (y_m, t_ms_list) in enumerate(zip(self.y_values, self.t_values)):
            y_cm = y_m * 100
            avg_t_ms = sum(t_ms_list) / len(t_ms_list)
            avg_t_s = avg_t_ms / 1000
            a_experimental = 2 * y_m / (avg_t_s ** 2)
            
            if a_theoretical != 0:
                error_percent = abs((a_theoretical - a_experimental) / a_theoretical) * 100
                total_error += error_percent
                error_count += 1
            
            results += f"Veri Seti {i+1} (y = {y_cm:.1f} cm):\n"
            results += f"  Olculen zamanlar: {', '.join(f'{t:.1f}' for t in t_ms_list)} ms\n"
            results += f"  Ortalama zaman: {avg_t_ms:.1f} ms = {avg_t_s:.3f} s\n"
            results += f"  Deneysel ivme: a = 2 × {y_m:.3f} / ({avg_t_s:.3f})² = {a_experimental:.4f} m/s²\n"
            
            if a_theoretical != 0:
                results += f"  Hata: %{error_percent:.2f}\n"
            
            results += "\n"
        
        if error_count > 0:
            avg_error = total_error / error_count
            results += f"ORTALAMA HATA: %{avg_error:.2f}\n\n"
        
        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(1.0, results)
    
    def plot_graph(self):
        if len(self.y_values) == 0:
            messagebox.showerror("Hata", "Grafik cizmek icin en az bir veri seti giriniz.")
            return
        
        t_squared = []
        y_values = []
        
        for y_m, t_ms_list in zip(self.y_values, self.t_values):
            avg_t_ms = sum(t_ms_list) / len(t_ms_list)
            avg_t_s = avg_t_ms / 1000
            t_squared.append(avg_t_s ** 2)
            y_values.append(y_m)
        
        slope, intercept = np.polyfit(t_squared, y_values, 1)
        a_experimental = 2 * slope
        
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.scatter(t_squared, y_values, color='blue', s=50, label='Deneysel Veri')
        
        line_x = np.linspace(min(t_squared), max(t_squared), 100)
        line_y = slope * line_x + intercept
        ax.plot(line_x, line_y, 'r-', linewidth=2, label=f'Dogrusal Uyum (egim={slope:.4f})')
        
        ax.set_xlabel('Zamanin Karesi (t²) [s²]')
        ax.set_ylabel('Mesafe (y) [m]')
        ax.set_title('Atwood Aleti: y-t² Grafigi')
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        graph_window = tk.Toplevel(self.root)
        graph_window.title("Atwood Aleti Grafigi")
        graph_window.geometry("900x700")
        
        canvas = FigureCanvasTkAgg(fig, master=graph_window)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        info_text = f"GRAFIK ANALIZI:\n"
        info_text += f"Dogrunun Egimi: {slope:.4f} m/s²\n"
        info_text += f"Deneysel Ivme (a = 2 × egim): {a_experimental:.4f} m/s²\n"
        
        m1_kg = self.m1.get() / 1000
        m2_kg = self.m2.get() / 1000
        a_theoretical = self.g * (m2_kg - m1_kg) / (m1_kg + m2_kg)
        
        if a_theoretical != 0:
            error_percent = abs((a_theoretical - a_experimental) / a_theoretical) * 100
            info_text += f"Teorik Ivme: {a_theoretical:.4f} m/s²\n"
            info_text += f"Hata: %{error_percent:.2f}"
        
        info_label = tk.Label(graph_window, text=info_text, justify=tk.LEFT, font=("Arial", 10))
        info_label.pack(padx=10, pady=10)
    
    def clear_data(self):
        self.y_values = []
        self.t_values = []
        for item in self.data_table.get_children():
            self.data_table.delete(item)
        self.results_text.delete(1.0, tk.END)
    
    def load_sample_data(self):
        self.y_cm_entry.delete(0, tk.END)
        self.y_cm_entry.insert(0, "60")
        self.t_ms_entry.delete(0, tk.END)
        self.t_ms_entry.insert(0, "656, 661, 654, 652, 659")
        self.add_data()
        
        self.y_cm_entry.delete(0, tk.END)
        self.y_cm_entry.insert(0, "50")
        self.t_ms_entry.delete(0, tk.END)
        self.t_ms_entry.insert(0, "580, 585, 582, 579, 583")

if __name__ == "__main__":
    root = tk.Tk()
    app = AtwoodCalculator(root)
    root.mainloop()