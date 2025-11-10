import datetime


# --- Data Jadwal Bus Pradita menggunakan Dictionary ---
# Setiap sesi adalah elemen dalam list, dan setiap sesi memiliki detail rute sebagai dictionary
# Format waktu: HH:MM

SCHEDULE_DATA: list[dict[str, ]] = [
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
        "waktu_total": "9:15 - 9:55", # Catatan: Di gambar, sesi 2 punya waktu total berbeda,
                                     # namun rute_segments menggunakan waktu 08:30 - 09:55.
                                     # Saya mengikuti segmen rute yang detail.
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

# --- Fungsi Utility untuk Konversi Waktu ---

def time_to_minutes(time_str: str) -> int:
    """Mengubah string waktu (HH:MM) menjadi total menit dari tengah malam."""
    try:
        dt = datetime.datetime.strptime(time_str, '%H:%M')
        return dt.hour * 60 + dt.minute
    except ValueError:
        return -1 # Nilai error

def minutes_to_time(minutes: int) -> str:
    """Mengubah total menit dari tengah malam menjadi string waktu (HH:MM)."""
    hours = minutes // 60
    mins = minutes % 60
    return f"{hours:02d}:{mins:02d}"

# --- Fungsi Utama Simulasi ---

def simulate_schedule(current_time_str: str):
    """
    Memproses jadwal dan menentukan status bus untuk waktu simulasi saat ini.
    :param current_time_str: Waktu saat ini untuk simulasi (misalnya '07:15').
    """
    
    # Konversi waktu simulasi saat ini ke menit
    current_time_minutes = time_to_minutes(current_time_str)
    
    print("==============================================")
    print(f"Jadwal Bus Mahasiswa Pradita")
    print(f"Waktu Simulasi Saat Ini: {current_time_str}")
    print("==============================================")

    # --- KODE REPETITION (OUTER LOOP) ---
    # Iterasi melalui setiap Sesi Jadwal
    for session in SCHEDULE_DATA:
        session_name = session["sesi"]
        session_time_range = session["waktu_total"]
        segments = session["rute_segments"]

        # Ambil waktu mulai dan akhir sesi dari segmen pertama dan terakhir
        start_time_str = segments[0]["waktu_berangkat"]
        end_time_str = segments[-1]["waktu_tiba"]
        
        session_start_min = time_to_minutes(start_time_str)
        session_end_min = time_to_minutes(end_time_str)

        print(f"\n--- {session_name}: {session_time_range} ---")

        # --- KODE CONDITIONAL (IF/ELSE) PADA TINGKAT SESI ---
        # Menentukan status umum Sesi
        if current_time_minutes < session_start_min:
            print(f"STATUS SESI: Belum Dimulai (Dimulai pukul {start_time_str})")
            session_status = "PENDING"
        elif current_time_minutes > session_end_min:
            print(f"STATUS SESI: Sudah Selesai (Selesai pukul {end_time_str})")
            session_status = "COMPLETED"
        else:
            print(f"STATUS SESI: Sedang Berlangsung")
            session_status = "ACTIVE"
        
        # --- KODE REPETITION (INNER/NESTED LOOP) ---
        # Iterasi melalui setiap SEGMENT Rute dalam Sesi
        for segment in segments:
            segment_name = segment["nama"]
            departure_min = time_to_minutes(segment["waktu_berangkat"])
            arrival_min = time_to_minutes(segment["waktu_tiba"])

            status_segment = ""
            
            # --- KODE CONDITIONAL (IF/ELSE) PADA TINGKAT SEGMENT ---
            if session_status == "COMPLETED":
                # Jika sesi sudah selesai, semua segmen juga selesai
                status_segment = "Selesai"
            elif session_status == "PENDING":
                # Jika sesi belum mulai, semua segmen belum mulai
                status_segment = "Belum Dimulai"
            elif current_time_minutes >= arrival_min:
                # KONDISI 1: Waktu saat ini melewati waktu tiba di akhir segmen
                status_segment = "Telah Tiba / Selesai"
            elif current_time_minutes >= departure_min and current_time_minutes < arrival_min:
                # KONDISI 2: Waktu saat ini berada di antara berangkat dan tiba (sedang di perjalanan)
                # Hitung sisa waktu
                remaining_time_min = arrival_min - current_time_minutes
                status_segment = f"Dalam Perjalanan (Tiba dalam {remaining_time_min} menit)"
            else:
                # KONDISI 3: Waktu saat ini sebelum waktu berangkat
                status_segment = "Menunggu Keberangkatan"
            # --- AKHIR KODE CONDITIONAL PADA TINGKAT SEGMENT ---
            
            # Menampilkan detail segmen
            print(f"  > Rute: {segment_name}")
            print(f"    Waktu: {minutes_to_time(departure_min)} - {minutes_to_time(arrival_min)}")
            print(f"    Status: {status_segment}")
            
    print("\n==============================================")
    print("Simulasi Selesai.")
    print("==============================================")

# --- Jalankan Simulasi ---

# Anda dapat mengubah waktu di bawah ini untuk melihat perubahan status:
# '07:15' -> Sesi 1 ACTIVE (di tengah)
# '10:30' -> Sesi 1 COMPLETED, Sesi 2 COMPLETED, Sesi 3 PENDING
# '14:40' -> Sesi 3 ACTIVE (di tengah)

print("--- RUN 1: Waktu 07:15 (Sesi 1 Aktif) ---")
simulate_schedule('07:15')

'''print("\n\n--- RUN 2: Waktu 10:30 (Antar Sesi) ---")
simulate_schedule('10:30')

print("\n\n--- RUN 3: Waktu 14:40 (Sesi 3 Aktif) ---")
simulate_schedule('14:40')'''