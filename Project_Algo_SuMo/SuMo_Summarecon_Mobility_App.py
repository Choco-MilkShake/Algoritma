import datetime

print('=== Welcome to SuMo : Summarecon Mobility App ===')

SCHEDULE_DATA_BUS = [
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
    },
    {
        "sesi": "Sesi 4",
        "waktu_total": "17:10 - 18:30",
        "rute_segments": [
            {"nama": "Pradita - Allogio", "waktu_berangkat": "17:10", "waktu_tiba": "17:30"},
            {"nama": "Allogio - Rawa Buntu", "waktu_berangkat": "17:30", "waktu_tiba": "18:30"},
        ]
    },
        {
        "sesi": "Sesi 1 (SMS)",
        "waktu_total": "11:55 - 12:10",
        "rute_segments": [
            {"nama": "Pradita - (SMS)", "waktu_berangkat": "11:55", "waktu_tiba": "12:10"},
            {"nama": "(SMS) - Pradita", "waktu_berangkat": "17:30", "waktu_tiba": "18:30"},
        ]
    },
        {
        "sesi": "Sesi 2 (SMS)",
        "waktu_total": "12:55 - 13:10",
        "rute_segments": [
            {"nama": "(SMS) - Pradita", "waktu_berangkat": "12:55", "waktu_tiba": "13:10"}
        ]
    },
]


SCHEDULE_DATA_TRAKA =[
    {
        "sesi": "Sesi 1",
        "waktu_total": "7:00 - 7:20",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "07:00", "waktu_tiba": "07:10"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "07:10", "waktu_tiba": "07:15"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "07:15", "waktu_tiba": "07:20"},
        ]
    },
    {
        "sesi": "Sesi 2",
        "waktu_total": "7:30 - 7:50",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "07:30", "waktu_tiba": "07:40"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "07:40", "waktu_tiba": "07:45"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "07:45", "waktu_tiba": "07:50"},
        ]
    },
    {
        "sesi": "Sesi 3",
        "waktu_total": "8:00 - 8:20",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "08:00", "waktu_tiba": "08:10"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "08:10", "waktu_tiba": "08:15"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "08:15", "waktu_tiba": "08:20"},
        ]
    },
    {
        "sesi": "Sesi 4",
        "waktu_total": "8:30 - 8:50",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "08:30", "waktu_tiba": "08:40"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "08:40", "waktu_tiba": "08:45"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "08:45", "waktu_tiba": "08:50"},
        ]
    },
    {
        "sesi": "Sesi 5",
        "waktu_total": "9:00 - 9:20",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "09:00", "waktu_tiba": "09:10"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "09:10", "waktu_tiba": "09:15"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "09:15", "waktu_tiba": "09:20"},
        ]
    },
    {
        "sesi": "Sesi 6",
        "waktu_total": "9:30 - 9:50",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "09:30", "waktu_tiba": "09:40"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "09:40", "waktu_tiba": "09:45"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "09:45", "waktu_tiba": "09:50"},
        ]
    },
    {
        "sesi": "Sesi 7",
        "waktu_total": "10:00 - 10:20",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "10:00", "waktu_tiba": "10:10"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "10:10", "waktu_tiba": "10:15"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "10:15", "waktu_tiba": "10:20"},
        ]
    },
    {
        "sesi": "Sesi 8",
        "waktu_total": "10:30 - 10:50",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "10:30", "waktu_tiba": "10:40"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "10:40", "waktu_tiba": "10:45"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "10:45", "waktu_tiba": "10:50"},
        ]
    },
    {
        "sesi": "Sesi 9",
        "waktu_total": "11:00 - 11:20",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "11:00", "waktu_tiba": "11:10"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "11:10", "waktu_tiba": "11:15"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "11:15", "waktu_tiba": "11:20"},
        ]
    },
    {
        "sesi": "Sesi 10",
        "waktu_total": "11:30 - 11:50",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "11:30", "waktu_tiba": "11:40"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "11:40", "waktu_tiba": "11:45"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "11:45", "waktu_tiba": "11:50"},
        ]
    },
    {
        "sesi": "Sesi 11",
        "waktu_total": "13:00 - 13:20",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "13:00", "waktu_tiba": "13:10"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "13:10", "waktu_tiba": "13:15"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "13:15", "waktu_tiba": "13:20"},
        ]
    },
    {
        "sesi": "Sesi 12",
        "waktu_total": "13:30 - 13:50",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "13:30", "waktu_tiba": "13:40"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "13:40", "waktu_tiba": "13:45"},
            {"nama": "SDC - Pradita", "waktu_berangkat": "13:45", "waktu_tiba": "13:50"},
        ]
    },
    {
        "sesi": "Sesi 13",
        "waktu_total": "14:00 - 14:20",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "14:00", "waktu_tiba": "14:10"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "14:10", "waktu_tiba": "14:15"},
            {"nama": "SDC - Pradita", "waktu_berangkat": "14:15", "waktu_tiba": "14:20"},
        ]
    },
    {
        "sesi": "Sesi 14",
        "waktu_total": "14:30 - 14:50",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "14:30", "waktu_tiba": "14:40"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "14:40", "waktu_tiba": "14:45"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "14:45", "waktu_tiba": "14:50"},
        ]
    },
    {
        "sesi": "Sesi 15",
        "waktu_total": "15:00 - 15:20",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "15:00", "waktu_tiba": "15:10"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "15:10", "waktu_tiba": "15:15"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "15:15", "waktu_tiba": "15:20"},
        ]
    },
    {
        "sesi": "Sesi 16",
        "waktu_total": "13:30 - 13:50",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "13:30", "waktu_tiba": "13:40"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "13:40", "waktu_tiba": "13:45"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "13:45", "waktu_tiba": "13:50"},
        ]
    },
    {
        "sesi": "Sesi 17",
        "waktu_total": "14:00 - 14:20",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "14:00", "waktu_tiba": "14:10"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "14:10", "waktu_tiba": "14:15"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "14:15", "waktu_tiba": "14:20"},
        ]
    },
    {
        "sesi": "Sesi 18",
        "waktu_total": "14:30 - 14:50",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "14:30", "waktu_tiba": "14:40"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "14:40", "waktu_tiba": "14:45"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "14:45", "waktu_tiba": "14:50"},
        ]
    },
    {
        "sesi": "Sesi 19",
        "waktu_total": "15:00 - 15:20",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "15:00", "waktu_tiba": "15:10"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "15:10", "waktu_tiba": "15:15"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "15:15", "waktu_tiba": "15:20"},
        ]
    },
    {
        "sesi": "Sesi 20",
        "waktu_total": "15:30 - 15:50",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "15:30", "waktu_tiba": "15:40"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "15:40", "waktu_tiba": "15:45"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "15:45", "waktu_tiba": "15:50"},
        ]
    },
    {
        "sesi": "Sesi 21",
        "waktu_total": "19:00 - 19:20",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "19:00", "waktu_tiba": "19:10"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "19:10", "waktu_tiba": "19:15"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "19:15", "waktu_tiba": "19:20"},
        ]
    },
    {
        "sesi": "Sesi 22",
        "waktu_total": "19:30 - 19:50",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "19:30", "waktu_tiba": "19:40"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "19:40", "waktu_tiba": "19:45"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "19:45", "waktu_tiba": "19:50"},
        ]
    },
    {
        "sesi": "Sesi 23",
        "waktu_total": "20:00 - 20:20",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "20:00", "waktu_tiba": "20:10"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "20:10", "waktu_tiba": "20:15"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "20:15", "waktu_tiba": "20:20"},
        ]
    },
    {
        "sesi": "Sesi 24",
        "waktu_total": "20:30 - 20:50",
        "rute_segments": [
            {"nama": "Allogio - Pradita", "waktu_berangkat": "20:30", "waktu_tiba": "20:40"},
            {"nama": "Pradita - SDC", "waktu_berangkat": "20:40", "waktu_tiba": "20:45"},
            {"nama": "SDC - Allogio", "waktu_berangkat": "20:45", "waktu_tiba": "20:50"},
        ]
    }
]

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


def simulate_schedule(current_dt, data_jadwal):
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
    for session in data_jadwal:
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
                status_segment = "Telah Tiba / Selesai"
            elif session_status == "PENDING":
                status_segment = "Menunggu Keberangkatan"
            elif current_time_minutes >= arrival_min:
                status_segment = "Telah Tiba / Selesai"
            elif current_time_minutes >= departure_min and current_time_minutes < arrival_min:
                remaining_time_min = arrival_min - current_time_minutes
                status_segment = f"DALAM PERJALANAN (Tiba dalam {remaining_time_min} menit)"
            else:
                status_segment = "Menunggu Keberangkatan"
            # --- AKHIR KODE CONDITIONAL PADA TINGKAT SEGMENT ---
            
            # Menampilkan detail segmen
            print(f"  > Rute: {segment_name}")
            print(f"    Waktu: {departure_time_str} - {arrival_time_str}")
            print(f"    Status: {status_segment}")

def admin_panel():
    print('Password Benar, Masuk ke Panel Admin')
    while True:
        pilihan_ubah = input('Jadwal apa yang ingin anda ubah (ketik "keluar" utk keluar dari admin panel)? ').lower()
        if pilihan_ubah == 'bus':
            banyak_jadwal = len(SCHEDULE_DATA_BUS)
            data_diubah = SCHEDULE_DATA_BUS
        elif pilihan_ubah == 'traka':
            banyak_jadwal = len(SCHEDULE_DATA_TRAKA)
            data_diubah = SCHEDULE_DATA_TRAKA
        elif pilihan_ubah == 'keluar':
            break

        while True:
            ubah_sesi = int(input('sesi berapa yang ingin anda hapus untuk hari ini (ketik "0" utk kembali)? '))
            if ubah_sesi == 0:
                break
            elif ubah_sesi in range(1, banyak_jadwal):
                data_diubah.pop(ubah_sesi-1)
            elif ubah_sesi not in range(banyak_jadwal):
                print('Pengubahan tidak valid, silahkan coba lagi')


while True:
    pilihan = input('Jadwal tranportasi apa yang ingin anda ketahui? (Traka / Bus) (ketik "keluar" untuk mengakhiri) : ').lower()
    if pilihan == 'bus':
        data_jadwal = SCHEDULE_DATA_BUS
        current_actual_time = datetime.datetime.now()
        simulate_schedule(current_actual_time, data_jadwal)

    elif pilihan == 'traka':
        data_jadwal = SCHEDULE_DATA_TRAKA
        current_actual_time = datetime.datetime.now()
        simulate_schedule(current_actual_time, data_jadwal)

    elif pilihan == 'keluar':
        break

    elif pilihan == 'admin':
        password = input('Masukkan Password utk Admin Panel : ')
        if password == '123456':
            admin_panel()
        else:
            print('Password salah, silahkan coba kembali')
    
    else:
        print('Pilihan tidak valid silahkan coba lagi :) ')




# 2. Contoh tambahan untuk melihat perubahan status (Simulasi waktu untuk testing)

# print("\n\n--- RUN SIMULASI: Waktu 07:15 (Sesi 1 Aktif) ---")
# simulate_schedule(datetime.datetime.strptime('07:15', '%H:%M'))

# print("\n\n--- RUN SIMULASI: Waktu 10:30 (Antar Sesi) ---")
# simulate_schedule(datetime.datetime.strptime('10:30', '%H:%M'))

# print("\n\n--- RUN SIMULASI: Waktu 17:50 (Sesi 4 Aktif) ---")
# simulate_schedule(datetime.datetime.strptime('17:50', '%H:%M'))
