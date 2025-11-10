# --- Data Jadwal Bus Pradita menggunakan Dictionary ---
# Setiap sesi adalah elemen dalam list, dan setiap sesi memiliki detail rute sebagai dictionary
# Format waktu: HH:MM (Digunakan sebagai string)

SCHEDULE_DATA = [
    {
        "sesi": "Sesi 1",
        "waktu_total": "6:00 - 7:30",
        "rute_segments": [
            {"nama": "Pradita - Rawa Buntu", "waktu_berangkat": "06:00", "waktu_tiba": "06:55"},
            {"nama": "Rawa Buntu - Allogio", "waktu_berangkat": "06:55", "waktu_tiba": "07:20"},
            {"nama": "Allogio - Pradita", "waktu_berangkat": "07:20", "waktu_tiba": "07:30"},
        ]
    },
    {
        "sesi": "Sesi 2",
        "waktu_total": "9:15 - 9:55",
        "rute_segments": [
            {"nama": "Pradita - Rawa Buntu", "waktu_berangkat": "08:30", "waktu_tiba": "09:15"},
            {"nama": "Rawa Buntu - Allogio", "waktu_berangkat": "09:15", "waktu_tiba": "09:45"},
            {"nama": "Allogio - Pradita", "waktu_berangkat": "09:45", "waktu_tiba": "09:55"},
        ]
    },
    {
        "sesi": "Sesi 3",
        "waktu_total": "14:00 - 14:55",
        "rute_segments": [
            {"nama": "Pradita - Rawa Buntu", "waktu_berangkat": "14:00", "waktu_tiba": "14:30"},
            {"nama": "Rawa Buntu - Allogio", "waktu_berangkat": "14:30", "waktu_tiba": "14:45"},
            {"nama": "Allogio - Pradita", "waktu_berangkat": "14:45", "waktu_tiba": "14:55"},
        ]
    }
]

# --- Fungsi Utama Display Jadwal Sederhana ---

def display_schedule_only(run_id):
    """
    Menampilkan jadwal bus tanpa perhitungan waktu yang kompleks.
    Hanya berfokus pada struktur data (dictionary) dan nested loop.
    Status bus diset secara sederhana berdasarkan nomor run_id untuk demonstrasi.
    """
    
    print("==============================================")
    print(f"Jadwal Bus Mahasiswa Pradita (Display Sederhana RUN {run_id})")
    
    # Menentukan status demonstrasi menggunakan KODE CONDITIONAL IF/ELSE
    if run_id == 1:
        demo_status = "ACTIVE" # Mengasumsikan Sesi 1 aktif
        demo_time = "07:00"
    elif run_id == 2:
        demo_status = "PENDING" # Mengasumsikan semua PENDING
        demo_time = "10:30"
    else:
        demo_status = "COMPLETED" # Mengasumsikan semua COMPLETED
        demo_time = "15:00"

    print(f"Status Simulasi Saat Ini: {demo_status} | Waktu Demo: {demo_time}")
    print("==============================================")

    # --- KODE REPETITION (OUTER LOOP) ---
    # Iterasi melalui setiap Sesi Jadwal
    for session in SCHEDULE_DATA:
        session_name = session["sesi"]
        session_time_range = session["waktu_total"]
        segments = session["rute_segments"]

        # Ambil waktu mulai dan akhir sesi (untuk display)
        start_time_str = segments[0]["waktu_berangkat"]
        end_time_str = segments[-1]["waktu_tiba"]
        
        # --- KODE CONDITIONAL (IF/ELSE) PADA TINGKAT SESI (Demo Sederhana) ---
        if demo_status == "ACTIVE":
            session_display_status = "Sedang Berlangsung"
        elif demo_status == "PENDING":
            session_display_status = "Menunggu Sesi"
        else:
            session_display_status = "Sesi Telah Selesai"
        
        print(f"\n--- {session_name}: {session_time_range} ({session_display_status}) ---")

        # --- KODE REPETITION (INNER/NESTED LOOP) ---
        # Iterasi melalui setiap SEGMENT Rute dalam Sesi
        for segment in segments:
            segment_name = segment["nama"]
            departure_time = segment["waktu_berangkat"]
            arrival_time = segment["waktu_tiba"]

            # --- KODE CONDITIONAL (IF/ELSE) PADA TINGKAT SEGMENT (Demo Sederhana) ---
            # Menentukan status segmen secara sederhana berdasarkan indeks dan status sesi
            if demo_status == "ACTIVE" and segments.index(segment) == 1:
                segment_status = "Bus Berjalan"
            elif demo_status == "ACTIVE" and segments.index(segment) < 1:
                 segment_status = "Telah Tiba / Selesai"
            else:
                segment_status = "Sesuai Sesi"
            # --- AKHIR KODE CONDITIONAL PADA TINGKAT SEGMENT ---
            
            # Menampilkan detail segmen
            print(f"  > Rute: {segment_name}")
            print(f"    Waktu: {departure_time} - {arrival_time}")
            print(f"    Status: {segment_status}")
            
    print("\n==============================================")
    print("Display Selesai.")
    print("==============================================")

# --- Jalankan Simulasi ---

# Kita panggil 3 kali untuk demonstrasi sederhana status PENDING, ACTIVE, dan COMPLETED
print("--- RUN 1: Menampilkan status AKTIF (Contoh Waktu 07:00) ---")
display_schedule_only(1)

'''print("\n\n--- RUN 2: Menampilkan status PENDING (Contoh Waktu 10:30) ---")
display_schedule_only(2)

print("\n\n--- RUN 3: Menampilkan status COMPLETED (Contoh Waktu 15:00) ---")
display_schedule_only(3)'''
