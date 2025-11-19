import rentalkendaraan as rk
import os

def main():

    db = rk.DatabaseConnection()

    while True:
        os.system('cls')
        print("====== Sistem Manajemen Rental Kendaraan ======")
        print("1. Kelola Karyawan")
        print("2. Kelola Pelanggan")
        print("3. Kelola Kendaraan")
        print("4. Kelola Supir")
        print("5. Pendaftaran")
        print("6. Sewa")
        print("7. Pembayaran")
        print("8. Riwayat Pendapatan")
        print("0. Keluar")
        opt = input("> ")

        if opt == "1": # Kelola Karyawan
            while True:
                os.system('cls')
                print("=============== Kelola Karyawan ===============")
                print("1. Tampilkan Seluruh Karyawan")
                print("2. Cari Karyawan")
                print("0. Kembali")
                sub_opt = input("> ")

                if sub_opt == "1":
                    os.system('cls')
                    db.tampilkan_karyawan()
                    input("Tekan ENTER untuk kembali...")
                elif sub_opt == "2":
                    while True:
                        os.system('cls')
                        print("================ Cari Karyawan ================")
                        print("1. Berdasarkan ID Karyawan")
                        print("2. Berdasarkan Nama")
                        print("3. Berdasarkan Posisi")
                        print("0. Kembali")
                        opt_3 = input("> ")
                        if opt_3 == "1":
                            id_karyawan = input("Masukkan ID Karyawan: ")
                            print("\n========== Hasil Pencarian Karyawan ==========")
                            db.cari_karyawan(id_karyawan=id_karyawan)
                            input("Tekan ENTER untuk kembali...")
                        elif opt_3 == "2":
                            nama = input("Masukkan Nama Karyawan: ")
                            print("\n========== Hasil Pencarian Karyawan ==========")
                            db.cari_karyawan(nama=nama)
                            input("Tekan ENTER untuk kembali...")
                        elif opt_3 == "3":
                            print("Posisi Karyawan: Analis Laporan | Staf Pendaftaran | Staf Pembayaran\n")
                            posisi = input("Masukkan Posisi Karyawan: ")
                            print("\n========== Hasil Pencarian Karyawan ==========")
                            db.cari_karyawan(posisi=posisi)
                            input("Tekan ENTER untuk kembali...")
                        elif opt_3 == "0":
                            break
                        else:
                            print("Opsi tidak valid!")
                            input("\nTekan ENTER untuk kembali...")
                elif sub_opt == "0":
                    break
                else:
                    print("Opsi tidak valid!")
                    input("\nTekan ENTER untuk kembali...")

        elif opt == "2": # Kelola Pelanggan
            while True:
                os.system('cls')
                print("============== Kelola Pelanggan ==============")
                print("1. Tampilkan Seluruh Pelanggan")
                print("2. Cari Pelanggan")
                print("3. Edit Data Pelanggan")
                print("4. Hapus Pelanggan")
                print("0. Kembali")
                sub_opt = input("> ")

                if sub_opt == "1":
                    os.system('cls')
                    db.tampilkan_pelanggan()
                    input("Tekan ENTER untuk kembali...")
                elif sub_opt == "2":
                    while True:
                        os.system('cls')
                        print("=============== Cari Pelanggan ===============")
                        print("1. Berdasarkan ID Pelanggan")
                        print("2. Berdasarkan Nama")
                        print("0. Kembali")
                        opt_3 = input("> ")
                        if opt_3 == "1":
                            id_pelanggan = input("Masukkan ID pelanggan: ")
                            print("\n========= Hasil Pencarian Pelanggan =========")
                            db.cari_pelanggan(id_pelanggan=id_pelanggan)
                            input("Tekan ENTER untuk kembali...")
                        elif opt_3 == "2":
                            nama = input("Masukkan nama pelanggan: ")
                            print("\n========= Hasil Pencarian Pelanggan =========")
                            db.cari_pelanggan(nama=nama)
                            input("Tekan ENTER untuk kembali...")
                        elif opt_3 == "0":
                            break
                        else:
                            print("Opsi tidak valid!")
                            input("\nTekan ENTER untuk kembali...")
                elif sub_opt == "3":
                    db.update_pelanggan()
                elif sub_opt == "4":
                    os.system('cls')
                    print("============ Hapus Data Pelanggan ============")
                    id_pelanggan = input("Masukkan ID Pelanggan yang akan dihapus: ")
                    db.hapus_pelanggan(id_pelanggan)
                    input("Tekan ENTER untuk kembali...")
                elif sub_opt == "0":
                    break
                else:
                    print("Opsi tidak valid!")
                    input("\nTekan ENTER untuk kembali...")
        
        elif opt == "3": # Kelola Kendaraan
            while True:
                os.system('cls')
                print("============== Kelola Kendaraan ==============")
                print("1. Tampilkan Seluruh Kendaraan")
                print("2. Cari Kendaraan")
                print("3. Edit Data Kendaraan")
                print("4. Hapus Kendaraan")
                print("0. Kembali")
                sub_opt = input("> ")

                if sub_opt == "1":
                    os.system('cls')
                    db.tampilkan_kendaraan()
                    input("Tekan ENTER untuk kembali...")
                elif sub_opt == "2":
                    while True:
                        os.system('cls')
                        print("=============== Cari Kendaraan ===============")
                        print("1. Berdasarkan Plat Nomor")
                        print("2. Berdasarkan Merek")
                        print("0. Kembali")
                        opt_3 = input("> ")
                        if opt_3 == "1":
                            plat_nomor = input("Masukkan Plat Nomor: ")
                            print("\n========== Hasil Pencarian Kendaraan ==========")
                            db.cari_kendaraan(plat_nomor=plat_nomor)
                            input("Tekan ENTER untuk kembali...")
                        elif opt_3 == "2":
                            merek = input("Masukkan Posisi Karyawan: ")
                            print("\n========== Hasil Pencarian Kendaraan ==========")
                            db.cari_kendaraan(merek=merek)
                            input("Tekan ENTER untuk kembali...")
                        elif opt_3 == "0":
                            break
                        else:
                            print("Opsi tidak valid!")
                            input("\nTekan ENTER untuk kembali...")
                elif sub_opt == "3":
                    db.update_kendaraan()
                elif sub_opt == "4":
                    os.system('cls')
                    print("============ Hapus Data Kendaraan ============")
                    plat_nomor = input("Masukkan Plat Nomor Kendaraan yang akan dihapus: ")
                    db.hapus_kendaraan(plat_nomor)
                    input("Tekan ENTER untuk kembali...")
                elif sub_opt == "0":
                    break
                else:
                    print("Opsi tidak valid!")
                    input("\nTekan ENTER untuk kembali...")

        elif opt == "4": # Kelola Supir
            while True:
                os.system('cls')
                print("============== Kelola Supir ==============")
                print("1. Tampilkan Seluruh Supir")
                print("2. Cari Supir")
                print("3. Edit Data Supir")
                print("4. Hapus Supir")
                print("0. Kembali")
                sub_opt = input("> ")

                if sub_opt == "1":
                    os.system('cls')
                    db.tampilkan_supir()
                    input("Tekan ENTER untuk kembali...")
                elif sub_opt == "2":
                    while True:
                        os.system('cls')
                        print("=============== Cari Supir ===============")
                        print("1. Berdasarkan ID Supir")
                        print("2. Berdasarkan Nama")
                        print("0. Kembali")
                        opt_3 = input("> ")
                        if opt_3 == "1":
                            id_supir = input("Masukkan ID Supir: ")
                            print("\n=========== Hasil Pencarian Supir ===========")
                            db.cari_supir(id_supir=id_supir)
                            input("Tekan ENTER untuk kembali...")
                        elif opt_3 == "2":
                            nama = input("Masukkan Nama Supir: ")
                            print("\n=========== Hasil Pencarian Supir ===========")
                            db.cari_supir(nama=nama)
                            input("Tekan ENTER untuk kembali...")
                        elif opt_3 == "0":
                            break
                        else:
                            print("Opsi tidak valid!")
                            input("\nTekan ENTER untuk kembali...")
                elif sub_opt == "3":
                    db.update_supir()
                elif sub_opt == "4":
                    os.system('cls')
                    print("============== Hapus Data Supir ==============")
                    id_supir = input("Masukkan ID Supir yang akan dihapus: ")
                    db.hapus_supir(id_supir)
                    input("Tekan ENTER untuk kembali...")
                elif sub_opt == "0":
                    break
                else:
                    print("Opsi tidak valid!")
                    input("\nTekan ENTER untuk kembali...")

        elif opt == "5": # Pendaftaran
            while True:
                os.system('cls')
                print("================= Pendaftaran =================")
                print("1. Pendaftaran Pelanggan")
                print("2. Pendaftaran Kendaraan")
                print("3. Pendaftaran Supir")
                print("0. Kembali")
                sub_opt = input("> ")

                if sub_opt == "1":
                    os.system('cls')
                    print("=========== Pendaftaran Pelanggan ===========")
                    id_karyawan = db.generate_id_karyawan()
                    db.daftar_pelanggan(id_karyawan)
                    input("\nTekan ENTER untuk kembali...")

                elif sub_opt == "2":
                    os.system('cls')
                    print("=========== Pendaftaran Kendaraan ===========")
                    db.daftar_kendaraan()
                    input("\nTekan ENTER untuk kembali...")

                elif sub_opt == "3":
                    os.system('cls')
                    print("============= Pendaftaran Supir =============")
                    id_karyawan = db.generate_id_karyawan()
                    plat_nomor = input("Masukkan Plat Nomor Kendaraan milik Supir: ")
                    db.daftar_supir(id_karyawan, plat_nomor)
                    input("\nTekan ENTER untuk kembali...")

                elif sub_opt == "0":
                    break
                else:
                    print("Opsi tidak valid!")
                    input("\nTekan ENTER untuk kembali...")

        elif opt == "6": # Sewa
            db.daftar_sewa()
            input("\nTekan ENTER untuk kembali...")

        elif opt == "7": # Pembayaran
            db.daftar_pembayaran()
            input("\nTekan ENTER untuk kembali...")

        elif opt == "8": # Riwayat Pendapatan
            while True:
                os.system('cls')
                print("============= Riwayat Pendapatan =============")
                print("1. Buat Riwayat Pendapatan")
                print("2. Tampilkan Riwayat Pendapatan")
                print("0. Kembali")
                sub_opt = input("> ")

                if sub_opt == "1":
                    db.buat_riwayat_pendapatan()
                    input("\nTekan ENTER untuk kembali...")
                elif sub_opt == "2":
                    os.system('cls')
                    db.tampilkan_riwayat_pendapatan()
                    input("\nTekan ENTER untuk kembali...")

                elif sub_opt == "0":
                    break
                else:
                    print("Opsi tidak valid!")
                    input("\nTekan ENTER untuk kembali...")

        elif opt == "0":
            print("\nTerima kasih telah menggunakan sistem ini!")
            break
        else:
            print("Opsi tidak valid!")
            input("\nTekan ENTER untuk kembali...")

if __name__ == "__main__":
    main()