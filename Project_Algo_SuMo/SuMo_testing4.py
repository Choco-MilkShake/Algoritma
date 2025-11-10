import datetime

# --- Data Jadwal Bus Pradita menggunakan Dictionary ---
# Data jadwal tetap menggunakan List of Dictionaries karena ini adalah cara terbaik
# dan paling sederhana di Python untuk merepresentasikan data terstruktur.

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

# --- Fungsi Utility untuk Konversi Waktu (Tanpa Try/Except) ---

def time_str_to_minutes(time_str):
    """
    Mengubah string waktu (HH:MM) menjadi total menit dari tengah malam.
    Asumsi: Format string selalu valid ('HH:MM').
    """
    # Memisahkan HH dan MM, lalu mengubahnya ke integer
    parts = time_str.split(':')
    hours = int(parts[0])
    minutes = int(parts[1])
    return hours * 60 + minutes

def minutes_to_time_str(minutes):
    """Mengubah total menit dari tengah malam menjadi string waktu (HH:MM)."""
    hours = minutes // 60
    mins = minutes % 60
    return f"{hours:02d}:{mins:02d}"

# --- Fungsi Utama Simulasi Real-Time ---

def simulate_schedule(current_dt):
    """
    Memproses jadwal dan menentukan status bus berdasarkan waktu nyata.
    :param current_dt: Objek datetime.datetime yang merepresentasikan waktu saat ini.
    """
    
    # Dapatkan waktu saat ini dalam format menit dari tengah malam
    current_time_str = current_dt.strftime('%H:%M')
    current_time_minutes = current_dt.hour * 60 + current_dt.minute
    
    print("==============================================")
    print(f"Jadwal Bus Mahasiswa Pradita - REAL TIME")
    print(f"Waktu Saat Ini: {current_time_str}")
    print("==============================================")

    # --- KODE REPETITION (OUTER LOOP) ---
    # Iterasi melalui setiap Sesi Jadwal
    for session in SCHEDULE_DATA:
        session_name = session["sesi"]
        session_time_range = session["waktu_total"]
        segments = session["rute_segments"]

        # Ambil waktu mulai dan akhir sesi
        start_time_str = segments[0]["waktu_berangkat"]
        end_time_str = segments[-1]["waktu_tiba"]
        
        session_start_min = time_str_to_minutes(start_time_str)
        session_end_min = time_str_to_minutes(end_time_str)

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
            departure_time_str = segment["waktu_berangkat"]
            arrival_time_str = segment["waktu_tiba"]
            
            departure_min = time_str_to_minutes(departure_time_str)
            arrival_min = time_str_to_minutes(arrival_time_str)

            status_segment = ""
            
            # --- KODE CONDITIONAL (IF/ELSE) PADA TINGKAT SEGMENT ---
            if session_status == "COMPLETED":
                # Sesi sudah lewat
                status_segment = "Telah Tiba / Selesai"
            elif session_status == "PENDING":
                # Sesi belum mulai
                status_segment = "Menunggu Keberangkatan"
            elif current_time_minutes >= arrival_min:
                # KONDISI 1: Waktu saat ini melewati waktu tiba segmen ini
                status_segment = "Telah Tiba / Selesai"
            elif current_time_minutes >= departure_min and current_time_minutes < arrival_min:
                # KONDISI 2: Waktu saat ini di antara berangkat dan tiba (di perjalanan)
                # Hitung sisa waktu
                remaining_time_min = arrival_min - current_time_minutes
                status_segment = f"DALAM PERJALANAN (Tiba dalam {remaining_time_min} menit)"
            else:
                # KONDISI 3: Waktu saat ini sebelum waktu berangkat segmen ini
                status_segment = "Menunggu Keberangkatan"
            # --- AKHIR KODE CONDITIONAL PADA TINGKAT SEGMENT ---
            
            # Menampilkan detail segmen
            print(f"  > Rute: {segment_name}")
            print(f"    Waktu: {departure_time_str} - {arrival_time_str}")
            print(f"    Status: {status_segment}")
            
    print("\n==============================================")
    print("Simulasi Real-Time Selesai.")
    print("==============================================")

    
print("--- RUN DENGAN WAKTU SESUNGGUHNYA ---")
# Mendapatkan waktu saat ini
current_actual_time = datetime.datetime.now()
simulate_schedule(current_actual_time)


# 2. Contoh tambahan untuk melihat perubahan status (Simulasi waktu untuk testing)

# print("\n\n--- RUN SIMULASI: Waktu 07:15 (Sesi 1 Aktif) ---")
# simulate_schedule(datetime.datetime.strptime('07:15', '%H:%M'))

# print("\n\n--- RUN SIMULASI: Waktu 10:30 (Antar Sesi) ---")
# simulate_schedule(datetime.datetime.strptime('10:30', '%H:%M'))
