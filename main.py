import pandas as pd
import tkinter as tk
from tkinter import messagebox

# ==========================
# KONSTANTA NAMA FILE EXCEL
# ==========================
EXCEL_FILE = "data_mahasiswa.xlsx"  


# ==========================
# STRUKTUR DATA: STACK
# ==========================
class HistoryStack:
    def __init__(self):
        self.stack = []  # list sebagai stack

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self.stack[-1]
        return None

    def is_empty(self):
        return len(self.stack) == 0

    def get_all(self):
        # dari yang terbaru ke yang terlama
        return list(reversed(self.stack))


# ==========================
# STRUKTUR DATA: QUEUE
# ==========================
class PrintQueue:
    def __init__(self):
        self.queue = []  # list sebagai queue

    def enqueue(self, item):
        self.queue.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.queue.pop(0)
        return None

    def is_empty(self):
        return len(self.queue) == 0

    def size(self):
        return len(self.queue)


# ==========================
# OOP I: CLASS MAHASISWA
# ==========================
class Mahasiswa:
    def __init__(self, nim, nama, nilai_tugas, nilai_kuis, nilai_uts, nilai_uas):
        # Variabel & tipe data
        self.nim = str(nim)
        self.nama = str(nama)
        self.nilai_tugas = float(nilai_tugas)
        self.nilai_kuis = float(nilai_kuis)
        self.nilai_uts = float(nilai_uts)
        self.nilai_uas = float(nilai_uas)
        self.nilai_akhir = self.hitung_nilai_akhir()

    # FUNCTION/METHOD: hitung nilai akhir
    def hitung_nilai_akhir(self):
        # Bobot nilai (bisa kamu ubah kalau mau)
        bobot_tugas = 0.25
        bobot_kuis = 0.15
        bobot_uts = 0.25
        bobot_uas = 0.35

        nilai_akhir = (
            self.nilai_tugas * bobot_tugas
            + self.nilai_kuis * bobot_kuis
            + self.nilai_uts * bobot_uts
            + self.nilai_uas * bobot_uas
        )
        return nilai_akhir


# ==========================
# OOP II: INHERITANCE & POLYMORPHISM
# ==========================
class MahasiswaDenganKategori(Mahasiswa):
    def __init__(self, nim, nama, nilai_tugas, nilai_kuis, nilai_uts, nilai_uas):
        super().__init__(nim, nama, nilai_tugas, nilai_kuis, nilai_uts, nilai_uas)
        self.kategori = self.tentukan_kategori()
        self.status = self.tentukan_status()

    # METHOD dengan pengkondisian (if-elif-else)
    def tentukan_kategori(self):
        n = self.nilai_akhir
        if n >= 85:
            return "A"
        elif n >= 75:
            return "B"
        elif n >= 65:
            return "C"
        elif n >= 55:
            return "D"
        else:
            return "E"

    def tentukan_status(self):
        # Minimal lulus kategori C (≥ 65)
        if self.nilai_akhir >= 65:
            return "LULUS"
        return "TIDAK LULUS"


# ==========================
# KELAS UTAMA SISTEM SIKMA
# ==========================
class SIKMASystem:
    def __init__(self, excel_file):
        self.excel_file = excel_file
        self.mahasiswa_list = []  # list of object
        self.history_stack = HistoryStack()
        self.print_queue = PrintQueue()

        self.load_data()

    # FUNCTION: load data dari Excel
    def load_data(self):
        try:
            df = pd.read_excel(self.excel_file)
        except FileNotFoundError:
            print(
                f"File {self.excel_file} tidak ditemukan.\n"
                f"Pastikan file ada di folder yang sama dengan main.py."
            )
            self.mahasiswa_list = []
            return

        # Pastikan kolom: NIM, NAMA, TUGAS, KUIS, UTS, UAS
        kolom_wajib = ["NIM", "NAMA", "TUGAS", "KUIS", "UTS", "UAS"]
        for kolom in kolom_wajib:
            if kolom not in df.columns:
                print(f"Kolom '{kolom}' tidak ditemukan di Excel.")
                print("Pastikan header persis: NIM, NAMA, TUGAS, KUIS, UTS, UAS")
                self.mahasiswa_list = []
                return

        self.mahasiswa_list = []

        # Perulangan baris DataFrame
        for _, row in df.iterrows():
            mhs = MahasiswaDenganKategori(
                row["NIM"],
                row["NAMA"],
                row["TUGAS"],
                row["KUIS"],
                row["UTS"],
                row["UAS"],
            )
            self.mahasiswa_list.append(mhs)

    # FUNCTION: cari mahasiswa berdasarkan NIM
    def cari_mahasiswa_by_nim(self, nim):
        nim = str(nim).strip()
        for mhs in self.mahasiswa_list:
            if mhs.nim == nim:
                # Simpan ke history (STACK)
                self.history_stack.push(mhs.nim)
                # Masuk ke antrian cetak (QUEUE)
                self.print_queue.enqueue(mhs.nim)
                return mhs
        return None

    # TAMBAHAN: cari mahasiswa berdasarkan NAMA (full name)
    def cari_mahasiswa_by_nama(self, nama):
        nama = str(nama).strip().lower()
        for mhs in self.mahasiswa_list:
            if mhs.nama.strip().lower() == nama:
                # Simpan ke history (STACK)
                self.history_stack.push(mhs.nim)
                # Masuk ke antrian cetak (QUEUE)
                self.print_queue.enqueue(mhs.nim)
                return mhs
        return None

    # FUNCTION: hitung peringkat berdasarkan nilai akhir
    def hitung_peringkat(self, nim):
        sorted_mhs = sorted(
            self.mahasiswa_list,
            key=lambda m: m.nilai_akhir,
            reverse=True,
        )

        for idx, mhs in enumerate(sorted_mhs, start=1):
            if mhs.nim == nim:
                return idx, len(sorted_mhs)

        return None, len(sorted_mhs)

    # FUNCTION: ambil history pencarian (stack)
    def get_history_list(self):
        return self.history_stack.get_all()

    # FUNCTION: ambil jumlah antrian print (queue)
    def get_print_queue_size(self):
        return self.print_queue.size()


# ==========================
# GUI PROGRAMMING DENGAN TKINTER (PREMIUM PINK)
# ==========================
class SIKMAGUI:
    def __init__(self, root, sikma_system):
        self.root = root
        self.sikma_system = sikma_system

        # ===============================
        #     PREMIUM PINK THEME
        # ===============================
        self.root.title("SIKMA - Sistem Kalkulasi Nilai Mahasiswa")
        self.root.geometry("700x550")
        self.root.configure(bg="#FFE4F0")  # pastel pink background

        # Modern Premium Font
        TITLE_FONT = ("Poppins", 18, "bold")
        LABEL_FONT = ("Poppins", 11)
        VALUE_FONT = ("Poppins", 11, "bold")

        # ===============================
        #       TITLE HEADER
        # ===============================
        self.label_judul = tk.Label(
            root,
            text="🎀 SIKMA - Sistem Kalkulasi Nilai Mahasiswa 🎀",
            font=TITLE_FONT,
            bg="#FFE4F0",
            fg="#FF5DA2"
        )
        self.label_judul.pack(pady=20)

        # ===============================
        #     CARD CONTAINER INPUT
        # ===============================
        self.frame_input = tk.Frame(
            root,
            bg="#FFD6EB",
            bd=2,
            relief="ridge"
        )
        self.frame_input.pack(pady=10, padx=20, fill="x")

        # Input NIM (PILIH SALAH SATU)
        self.label_nim = tk.Label(
            self.frame_input,
            text="Masukkan NIM (PILIH SALAH SATU):",
            bg="#FFD6EB",
            fg="#FF5DA2",
            font=LABEL_FONT
        )
        self.label_nim.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        self.entry_nim = tk.Entry(
            self.frame_input,
            width=30,
            font=("Poppins", 11),
            bd=2,
            relief="flat"
        )
        self.entry_nim.grid(row=0, column=1, padx=5, pady=10)

        # Input Nama (PILIH SALAH SATU)
        self.label_nama_input = tk.Label(
            self.frame_input,
            text="Masukkan Nama (PILIH SALAH SATU):",
            bg="#FFD6EB",
            fg="#FF5DA2",
            font=LABEL_FONT
        )
        self.label_nama_input.grid(row=1, column=0, padx=10, pady=10, sticky="w")

        self.entry_nama = tk.Entry(
            self.frame_input,
            width=30,
            font=("Poppins", 11),
            bd=2,
            relief="flat"
        )
        self.entry_nama.grid(row=1, column=1, padx=5, pady=10)

        # Premium Button (tetap satu tombol untuk kedua opsi)
        self.button_cari = tk.Button(
            self.frame_input,
            text="Cari Nilai",
            font=("Poppins", 11, "bold"),
            bg="#FF8DC7",
            fg="#FFFFFF",
            activebackground="#FF5DA2",
            activeforeground="#FFF",
            relief="flat",
            padx=15,
            pady=5,
            command=self.cari_nilai
        )
        self.button_cari.grid(row=0, column=2, padx=10, rowspan=2)

        # ===============================
        #    CARD RESULT AREA (PREMIUM)
        # ===============================
        self.frame_hasil = tk.Frame(
            root,
            bg="#FFD6EB",
            bd=2,
            relief="ridge"
        )
        self.frame_hasil.pack(pady=15, padx=20, fill="x")

        self.label_nama_val = tk.Label(
            self.frame_hasil,
            text="Nama  : -",
            bg="#FFD6EB",
            fg="#FF5DA2",
            font=VALUE_FONT,
            anchor="w"
        )
        self.label_nama_val.pack(fill="x", padx=10, pady=3)

        self.label_nilai_akhir_val = tk.Label(
            self.frame_hasil,
            text="Nilai Akhir : -",
            bg="#FFD6EB",
            fg="#FF5DA2",
            font=VALUE_FONT,
            anchor="w"
        )
        self.label_nilai_akhir_val.pack(fill="x", padx=10, pady=3)

        self.label_kategori_val = tk.Label(
            self.frame_hasil,
            text="Kategori Nilai : -",
            bg="#FFD6EB",
            fg="#FF5DA2",
            font=VALUE_FONT,
            anchor="w"
        )
        self.label_kategori_val.pack(fill="x", padx=10, pady=3)

        self.label_status_val = tk.Label(
            self.frame_hasil,
            text="Status Kelulusan : -",
            bg="#FFD6EB",
            fg="#FF5DA2",
            font=VALUE_FONT,
            anchor="w"
        )
        self.label_status_val.pack(fill="x", padx=10, pady=3)

        self.label_peringkat_val = tk.Label(
            self.frame_hasil,
            text="Peringkat : -",
            bg="#FFD6EB",
            fg="#FF5DA2",
            font=VALUE_FONT,
            anchor="w"
        )
        self.label_peringkat_val.pack(fill="x", padx=10, pady=3)

        # ===============================
        #   CARD HISTORY + QUEUE
        # ===============================
        self.frame_info = tk.Frame(
            root,
            bg="#FFE4F0",
            bd=2,
            relief="flat"
        )
        self.frame_info.pack(pady=15, padx=20, fill="x")

        self.label_history_title = tk.Label(
            self.frame_info,
            text="Riwayat Pencarian (Stack):",
            bg="#FFE4F0",
            fg="#FF5DA2",
            font=LABEL_FONT,
            anchor="w"
        )
        self.label_history_title.pack(fill="x")

        self.label_history_val = tk.Label(
            self.frame_info,
            text="-",
            bg="#FFE4F0",
            fg="#FF5DA2",
            font=VALUE_FONT,
            anchor="w",
            justify="left"
        )
        self.label_history_val.pack(fill="x", pady=3)

        self.label_queue_val = tk.Label(
            self.frame_info,
            text="Jumlah Antrian Cetak (Queue): 0",
            bg="#FFE4F0",
            fg="#FF5DA2",
            font=VALUE_FONT,
            anchor="w"
        )
        self.label_queue_val.pack(fill="x", pady=3)

    # ===============================
    #  EVENT: Klik Tombol Cari Nilai
    # ===============================
    def cari_nilai(self):
        nim = self.entry_nim.get().strip()
        nama_input = self.entry_nama.get().strip()

        # Validasi: minimal salah satu diisi
        if nim == "" and nama_input == "":
            messagebox.showwarning("Peringatan", "NIM atau Nama harus diisi!")
            return

        # Prioritas: jika NIM diisi, gunakan NIM; jika tidak, gunakan Nama
        if nim != "":
            mhs = self.sikma_system.cari_mahasiswa_by_nim(nim)
            mode = "nim"
        else:
            mhs = self.sikma_system.cari_mahasiswa_by_nama(nama_input)
            mode = "nama"

        if mhs is None:
            if mode == "nim":
                messagebox.showerror(
                    "Error",
                    f"Data mahasiswa dengan NIM {nim} tidak ditemukan 😢",
                )
            else:
                messagebox.showerror(
                    "Error",
                    f"Data mahasiswa dengan nama '{nama_input}' tidak ditemukan 😢",
                )
            return

        peringkat, jumlah = self.sikma_system.hitung_peringkat(mhs.nim)

        self.label_nama_val.config(text=f"Nama  : {mhs.nama}")
        self.label_nilai_akhir_val.config(text=f"Nilai Akhir : {mhs.nilai_akhir:.2f}")
        self.label_kategori_val.config(text=f"Kategori Nilai : {mhs.kategori}")
        self.label_status_val.config(text=f"Status Kelulusan : {mhs.status}")
        self.label_peringkat_val.config(
            text=f"Peringkat : {peringkat} dari {jumlah} mahasiswa"
        )

        history_list = self.sikma_system.get_history_list()
        self.label_history_val.config(
            text=", ".join(history_list) if history_list else "-"
        )

        self.label_queue_val.config(
            text=f"Jumlah Antrian Cetak (Queue): {self.sikma_system.get_print_queue_size()}"
        )


# ==========================
# FUNGSI MAIN PROGRAM
# ==========================
def main():
    sikma_system = SIKMASystem(EXCEL_FILE)

    root = tk.Tk()
    app = SIKMAGUI(root, sikma_system)
    root.mainloop()


if __name__ == "__main__":
    main()
