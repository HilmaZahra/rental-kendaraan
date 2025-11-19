from pymongo import MongoClient
from datetime import datetime
import os

class DatabaseConnection:
    def __init__(self):
        self.client = MongoClient("mongodb://localhost:27017/")
        self.db = self.client["rentalkendaraan"]

        self.karyawan = self.db["karyawan"]
        self.kendaraan = self.db["kendaraan"]
        self.supir = self.db["supir"]
        self.pelanggan = self.db["pelanggan"]
        self.pendaftaranpelanggan = self.db["pendaftaranpelanggan"]
        self.pendaftaransupir = self.db["pendaftaransupir"]
        self.sewa = self.db["sewa"]
        self.pembayaran = self.db["pembayaran"]
        self.riwayatpendapatan = self.db["riwayatpendapatan"]

    # KARYAWAN
    def tampilkan_karyawan(self):
        print("============ Data Seluruh Karyawan ============")
        i = 0
        for data in self.karyawan.find():
            i += 1
            print("ID Karyawan\t: ", data["id_karyawan"])
            print("Nama\t\t: ", data["nama"])
            print("No Identitas\t: ", data["no_identitas"])
            print("Posisi\t\t: ", data["posisi"])
            print("Alamat\t\t: ", data["alamat"])
            print("No Telepon\t: ", data["no_telp"], "\n")

    def cari_karyawan(self, id_karyawan=None, nama=None, posisi=None):
        pipeline = []
        query = {}
        if id_karyawan:
            query["id_karyawan"] = {"$regex": id_karyawan}
        if nama:
            query["nama"] = {"$regex": nama, "$options": "i"}
        if posisi:
            query["posisi"] = {"$regex": posisi, "$options": "i"}
        
        if query:
            pipeline.append({"$match": query})
        hasil = db.karyawan.aggregate(pipeline)

        found = False
        i = 0
        for data in hasil:
            found = True
            i += 1
            print("ID Karyawan\t: ", data["id_karyawan"])
            print("Nama\t\t: ", data["nama"])
            print("No Identitas\t: ", data["no_identitas"])
            print("Posisi\t\t: ", data["posisi"])
            print("Alamat\t\t: ", data["alamat"])
            print("No Telepon\t: ", data["no_telp"], "\n")
        
        if not found:
            print("Tidak ada data karyawan yang ditemukan sesuai dengan pencarian.\n")

    def generate_id_karyawan(self):
        template_id_karyawan = "K1234562"
        while True:
            id_manual_karyawan = input("Masukkan 2 digit ID Karyawan yang bertugas: ")
            if len(id_manual_karyawan) == 2 and id_manual_karyawan.isdigit():
                return template_id_karyawan + id_manual_karyawan
            else:
                print("ID Karyawan harus 2 digit angka!")

    # PELANGGAN
    def daftar_pelanggan(self, id_karyawan):
        while True:
            dua_digit = input("Masukkan 2 digit ID Pelanggan: ")
            if len(dua_digit) != 2 or not dua_digit.isdigit():
                print("ID harus 2 digit angka!\n")
                continue
            
            template_id = "P1234561"
            id_pelanggan = template_id + dua_digit
            
            # Validasi id pelanggan
            if self.pelanggan.find_one({"id_pelanggan": id_pelanggan}):
                print("ID Pelanggan sudah terdaftar!\n")
                continue
            else:
                break

        nama = input("Nama Pelanggan: ")
        no_identitas = int(input("No Identitas: "))
        alamat = input("Alamat: ")
        no_telp = input("No Telepon: ")

        data_pelanggan = {
            "id_pelanggan": id_pelanggan,
            "nama": nama,
            "no_identitas": no_identitas,
            "alamat": alamat,
            "no_telp": no_telp
        }
        self.pelanggan.insert_one(data_pelanggan)
        print("\nData pelanggan berhasil ditambahkan.")

        tanggal_daftar = datetime.now().strftime("%d-%m-%Y")
        data_pendaftaran = {
            "id_pelanggan": id_pelanggan,
            "id_karyawan": id_karyawan,
            "tgl_daftar": tanggal_daftar
        }
        self.pendaftaranpelanggan.insert_one(data_pendaftaran)
        print("Data pendaftaran pelanggan berhasil ditambahkan.")
        print(f"ID Pelanggan\t: {id_pelanggan}")
        print(f"ID Karyawan\t: {id_karyawan}")
        print(f"Tanggal Daftar\t: {tanggal_daftar}")

    def tampilkan_pelanggan(self):
        print("=========== Data Seluruh Pelanggan ===========")
        i = 0
        for data in self.pelanggan.find():
            i += 1
            print("ID Pelanggan\t: ", data["id_pelanggan"])
            print("Nama\t\t: ", data["nama"])
            print("No Identitas\t: ", data["no_identitas"])
            print("Alamat\t\t: ", data["alamat"])
            print("No Telepon\t: ", data["no_telp"], "\n")

    def cari_pelanggan(self, id_pelanggan=None, nama=None):
        pipeline = []
        query = {}
        if id_pelanggan:
            query["id_pelanggan"] = {"$regex": id_pelanggan, "$options": "i"}
        if nama:
            query["nama"] = {"$regex": nama, "$options": "i"}
        
        if query:
            pipeline.append({"$match": query})
        hasil = self.pelanggan.aggregate(pipeline)

        found = False
        i = 0
        for data in hasil:
            found = True
            print("ID Pelanggan\t: ", data["id_pelanggan"])
            print("Nama\t\t: ", data["nama"])
            print("No Identitas\t: ", data["no_identitas"])
            print("Alamat\t\t: ", data["alamat"])
            print("No Telepon\t: ", data["no_telp"], "\n")

        if not found:
            print("Tidak ada data karyawan yang ditemukan sesuai dengan pencarian.\n")

    def update_pelanggan(self):
        while True:
            os.system('cls')
            print("============= Edit Data Pelanggan =============")

            if not hasattr(self, 'id_pelanggan'):
                dua_digit = input("Masukkan ID Pelanggan yang akan di edit: ")
                template_id = "P1234561"
                self.id_pelanggan = template_id + dua_digit
            
            db.cari_pelanggan(id_pelanggan=self.id_pelanggan)

            print("Pilih Data yang ingin di edit:")
            print("1. Nama")
            print("2. No Identitas")
            print("3. Alamat")
            print("4. No Telepon")
            print("0. Kembali")
            opt = input("> ")

            if opt == "1":
                nama_baru = input("Masukkan Nama Baru: ")
                db.pelanggan.update_one(
                    {"id_pelanggan": self.id_pelanggan},
                    {"$set": {"nama": nama_baru}}
                )
                print("Nama berhasil diperbarui.")
                input("\nTekan ENTER untuk kembali...")
            elif opt == "2":
                no_identitas_baru = int(input("Masukkan No Identitas Baru: "))

                # Validasi No Identitas
                duplikat = db.pelanggan.find_one({"no_identitas": no_identitas_baru})
                if duplikat:
                    print("No Identitas sudah digunakan oleh pelanggan lain.")
                else:
                    db.pelanggan.update_one(
                        {"id_pelanggan": self.id_pelanggan},
                        {"$set": {"no_identitas": no_identitas_baru}}
                    )
                    print("No Identitas berhasil diperbarui.")
                input("\nTekan ENTER untuk kembali...")
            elif opt == "3":
                alamat_baru = input("Masukkan Alamat Baru: ")
                db.pelanggan.update_one(
                    {"id_pelanggan": self.id_pelanggan},
                    {"$set": {"alamat": alamat_baru}}
                )
                print("Alamat berhasil diperbarui.")
                input("\nTekan ENTER untuk kembali...")
            elif opt == "4":
                no_telp_baru = input("Masukkan No Telepon Baru: ")
                db.pelanggan.update_one(
                    {"id_pelanggan": self.id_pelanggan},
                    {"$set": {"no_telp": no_telp_baru}}
                )
                print("No Telepon berhasil diperbarui.")
                input("\nTekan ENTER untuk kembali...")
            elif opt == "0":
                del self.id_pelanggan
                break
            else:
                print("Opsi tidak valid!")
                input("Tekan ENTER untuk kembali...")

    def hapus_pelanggan(self, dua_digit_pelanggan):
        template_id = "P1234561"
        self.id_pelanggan = template_id + dua_digit_pelanggan

        pelanggan = self.pelanggan.find_one({"id_pelanggan": self.id_pelanggan})
        if not pelanggan:
            print(f"ID Pelanggan {self.id_pelanggan} tidak ditemukan!\n")
            return
        
        db.cari_pelanggan(id_pelanggan=self.id_pelanggan)

        konfirmasi = input("Apakah Anda yakin ingin menghapus pelanggan tersebut? (y/n): ").lower()
        if konfirmasi == 'y':
            self.pelanggan.delete_one({"id_pelanggan": self.id_pelanggan})
            print(f"Pelanggan dengan ID {self.id_pelanggan} berhasil dihapus.\n")
        else:
            print("Penghapusan dibatalkan.\n")

    # KENDARAAN
    def daftar_kendaraan(self):
        print("Masukkan data kendaraan!")
        
        # Validasi plat nomor
        while True:
            plat_nomor = input("Plat Nomor: ")
            if self.kendaraan.find_one({"plat_nomor": plat_nomor}):
                print("Plat nomor sudah terdaftar!\n")
                continue
            else:
                break
            
        tipe_kendaraan = input("Tipe Kendaraan (Mobil/Motor): ")
        merek = input("Merek Kendaraan: ")
            
        while True:
            try:
                tahun = int(input("Tahun Kendaraan: "))
                break
            except ValueError:
                print("Tahun harus berupa angka!\n")
        
        data_kendaraan = {
            "plat_nomor": plat_nomor,
            "tipe_kendaraan": tipe_kendaraan,
            "merek": merek,
            "tahun": tahun,
            "status": "Tersedia"
        }
        self.kendaraan.insert_one(data_kendaraan)
        print(f"Kendaraan dengan Plat Nomor {plat_nomor} berhasil didaftarkan!")
    
    def tampilkan_kendaraan(self):
        print("=========== Data Seluruh Kendaraan ===========")
        i = 0
        for data in self.kendaraan.find():
            i += 1
            print("Plat Nomor\t: ", data["plat_nomor"])
            print("Tipe Kendaraan\t: ", data["tipe_kendaraan"])
            print("Merek\t\t: ", data["merek"])
            print("Tahun\t\t: ", data["tahun"])
            print("Status\t\t: ", data["status"], "\n")

    def cari_kendaraan(self, plat_nomor=None, merek=None):
        pipeline = []
        query = {}
        if plat_nomor:
            query["plat_nomor"] = {"$regex": plat_nomor, "$options": "i"}
        if merek:
            query["merek"] = {"$regex": merek, "$options": "i"}
        
        if query:
            pipeline.append({"$match": query})
        hasil = self.kendaraan.aggregate(pipeline)

        found = False
        i = 0
        for data in hasil:
            found = True
            i += 1
            print("Plat Nomor\t: ", data["plat_nomor"])
            print("Tipe Kendaraan\t: ", data["tipe_kendaraan"])
            print("Merek\t\t: ", data["merek"])
            print("Tahun\t\t: ", data["tahun"])
            print("Status\t\t: ", data["status"], "\n")
        
        if not found:
            print("Tidak ada data karyawan yang ditemukan sesuai dengan pencarian.\n")

    def update_kendaraan(self):
        while True:
            os.system('cls')
            print("============= Edit Data Kendaraan =============")

            if not hasattr(self, 'plat_nomor'):
                self.plat_nomor = input("Masukkan Plat Nomor Kendaraan yang akan di edit: ")
            
            db.cari_kendaraan(plat_nomor=self.plat_nomor)

            print("Pilih Data yang ingin di edit:")
            print("1. Tipe Kendaraan")
            print("2. Merek")   
            print("3. Tahun")
            print("0. Kembali")
            opt = input("> ")

            if opt == "1":
                tipe_kendaraan_baru = input("Masukkan Tipe Kendaraan Baru: ")
                db.kendaraan.update_one(
                    {"plat_nomor": self.plat_nomor},
                    {"$set": {"tipe_kendaraan": tipe_kendaraan_baru}}
                )
                print("Tipe Kendaraan berhasil diperbarui.")
                input("\nTekan ENTER untuk kembali...")
            elif opt == "2":
                merek_baru = input("Masukkan Tipe Kendaraan Baru: ")
                db.kendaraan.update_one(
                    {"plat_nomor": self.plat_nomor},
                    {"$set": {"merek": merek_baru}}
                )
                print("Merek Kendaraan berhasil diperbarui.")
                input("\nTekan ENTER untuk kembali...")
            elif opt == "3":
                tahun_baru = input("Masukkan Alamat Baru: ")
                db.kendaraan.update_one(
                    {"plat_nomor": self.plat_nomor},
                    {"$set": {"tahun": tahun_baru}}
                )
                print("Tahun Kendaraan berhasil diperbarui.")
                input("\nTekan ENTER untuk kembali...")
            elif opt == "0":
                del self.plat_nomor
                break
            else:
                print("Opsi tidak valid!")
                input("Tekan ENTER untuk kembali...")

    def hapus_kendaraan(self, plat_nomor):
        # Cek kendaraan berdasarkan plat nomor
        kendaraan = self.kendaraan.find_one({"plat_nomor": plat_nomor})
        if not kendaraan:
            print(f"Plat Nomor {plat_nomor} tidak ditemukan di koleksi kendaraan!\n")
            return
        
        # Konfirmasi penghapusan kendaraan
        konfirmasi = input(f"Apakah Anda yakin ingin menghapus kendaraan dengan Plat Nomor {plat_nomor}? (y/n): ").lower()
        if konfirmasi == 'y':
            # Cek apakah plat nomor terkait di koleksi supir
            supir_terkait = self.supir.find_one({"plat_nomor": plat_nomor})
            if supir_terkait:
                print(f"\nPlat Nomor {plat_nomor} terhubung dengan Supir {supir_terkait['nama']}.")
                # Konfirmasi penghapusan supir terkait
                input(f"Supir terkait akan terhapus. Masih ingin menghapus kendaraan dengan Plat Nomor {plat_nomor}? (y/n): ").lower()
                print("\nMenghapus data supir yang terkait...\n")
                self.supir.delete_one({"plat_nomor": plat_nomor})
                print(f"Data Supir dengan Plat Nomor {plat_nomor} berhasil dihapus.")
            
            # Hapus kendaraan
            self.kendaraan.delete_one({"plat_nomor": plat_nomor})
            print(f"\nKendaraan dengan Plat Nomor {plat_nomor} berhasil dihapus.\n")
        else:
            print("Penghapusan dibatalkan.\n")


    # SUPIR
    def daftar_supir(self, id_karyawan, plat_nomor):
        kendaraan = self.kendaraan.find_one({"plat_nomor": plat_nomor})
        if not kendaraan:
            print(f"Plat nomor {plat_nomor} tidak ditemukan!")
            print("Daftarkan kendaraan Anda terlebih dahulu.\n")
            return
        
        # Validasi ID Supir
        while True:
            dua_digit = input("Masukkan 2 digit ID Supir: ")
            if len(dua_digit) != 2 or not dua_digit.isdigit():
                print("ID harus 2 digit angka!\n")
                continue
                
            template_id = "S1234563"
            id_supir = template_id + dua_digit

            # Cek duplikat ID Supir
            if self.supir.find_one({"id_supir": id_supir}):
                print("ID Supir sudah terdaftar!\n")
            else:
                break
        
        nama = input("Nama Supir: ")

        # Validasi input nomor identitas
        while True:  
            try:
                no_identitas = int(input("No Identitas: "))
                if self.supir.find_one({"no_identitas": no_identitas}):
                    print("No Identitas sudah terdaftar!\n")
                else:
                    break
            except ValueError:
                print("No Identitas harus berupa angka!\n")

        # Validasi input nomor SIM
        while True:  
            try:
                no_sim = int(input("No SIM: "))
                if self.supir.find_one({"no_sim": no_sim}):
                    print("No SIM sudah terdaftar!\n")
                else:
                    break
            except ValueError:
                print("No SIM harus berupa angka!\n")
        
        no_telp = input("No Telepon: ")

        data_supir = {
            "id_supir": id_supir,
            "plat_nomor": plat_nomor,
            "nama": nama,
            "no_identitas": no_identitas,
            "no_sim": no_sim,
            "status": "Tersedia",
            "no_telp": no_telp
        }
        self.supir.insert_one(data_supir)
        print("\nData supir berhasil ditambahkan.")

        tanggal_daftar = datetime.now().strftime("%d-%m-%Y")
        data_pendaftaran = {
            "id_supir": id_supir,
            "plat_nomor": plat_nomor,
            "id_karyawan": id_karyawan,
            "tgl_daftar": tanggal_daftar
        }
        self.pendaftaransupir.insert_one(data_pendaftaran)
        print("Data pendaftaran supir berhasil ditambahkan.")
        print(f"ID Supir\t: {id_supir}")
        print(f"Plat Nomor\t: {plat_nomor}")
        print(f"ID Karyawan\t: {id_karyawan}")
        print(f"Tanggal Daftar\t: {tanggal_daftar}")

    def tampilkan_supir(self):
        print("============= Data Seluruh Supir =============")
        i = 0
        for data in self.supir.find():
            i += 1
            print("ID Supir\t: ", data["id_supir"])
            print("Plat Nomor\t: ", data["plat_nomor"])
            print("Nama\t\t: ", data["nama"])
            print("No Identitas\t: ", data["no_identitas"])
            print("No SIM\t\t: ", data["no_sim"])
            print("Status\t\t: ", data["status"])
            print("No Telepon\t: ", data["no_telp"], "\n")
    
    def cari_supir(self, id_supir=None, nama=None):
        pipeline = []
        query = {}
        if id_supir:
            query["id_supir"] = {"$regex": id_supir, "$options": "i"}
        if nama:
            query["nama"] = {"$regex": nama, "$options": "i"}
        
        if query:
            pipeline.append({"$match": query})
        hasil = self.supir.aggregate(pipeline)

        found = False
        i = 0
        for data in hasil:
            found = True
            i += 1
            print("ID Supir\t: ", data["id_supir"])
            print("Plat Nomor\t: ", data["plat_nomor"])
            print("Nama\t\t: ", data["nama"])
            print("No Identitas\t: ", data["no_identitas"])
            print("No SIM\t\t: ", data["no_sim"])
            print("Status\t\t: ", data["status"])
            print("No Telepon\t: ", data["no_telp"], "\n")

        if not found:
            print("Tidak ada data karyawan yang ditemukan sesuai dengan pencarian.\n")

    def update_supir(self):
        while True:
            os.system('cls')
            print("============= Edit Data Supir =============")

            if not hasattr(self, 'id_supir'):
                dua_digit = input("Masukkan ID Supir yang akan di edit: ")
                template_id = "S1234563"
                self.id_supir = template_id + dua_digit
            
            db.cari_supir(id_supir=self.id_supir)

            print("Pilih Data yang ingin di edit:")
            print("1. Nama")
            print("2. Plat Nomor Kendaraan")
            print("3. No Identitas")
            print("4. No SIM")
            print("5. No Telepon")
            print("0. Kembali")
            opt = input("> ")

            if opt == "1":
                nama_baru = input("Masukkan Nama Baru: ")
                db.supir.update_one(
                    {"id_supir": self.id_supir},
                    {"$set": {"nama": nama_baru}}
                )
                print("Nama Supir berhasil diperbarui.")
                input("\nTekan ENTER untuk kembali...")

            elif opt == "2":
                plat_nomor_baru = input("Masukkan Plat Nomor Kendaraan Baru: ")
                
                # Validasi Plat Nomor Kendaraan
                kendaraan = db.kendaraan.find_one({"plat_nomor": plat_nomor_baru})
                if kendaraan:
                    db.supir.update_one(
                        {"id_supir": self.id_supir},
                        {"$set": {"plat_nomor": plat_nomor_baru}}
                    )
                    print("Plat Nomor berhasil diperbarui.")
                else:
                    print("Plat Nomor tidak ditemukan di koleksi kendaraan. Pembaruan dibatalkan.")
                
                input("\nTekan ENTER untuk kembali...")

            elif opt == "3":
                no_identitas_baru = int(input("Masukkan No Identitas Baru: "))

                # Validasi No Identitas
                duplikat = db.supir.find_one({"no_identitas": no_identitas_baru})
                if duplikat:
                    print("No Identitas sudah digunakan oleh supir lain.")
                else:
                    db.supir.update_one(
                        {"id_supir": self.id_supir},
                        {"$set": {"no_identitas": no_identitas_baru}}
                    )
                    print("No Identitas berhasil diperbarui.")
                input("\nTekan ENTER untuk kembali...")

            elif opt == "4":
                no_sim_baru = int(input("Masukkan No Identitas Baru: "))

                # Validasi No SIM
                duplikat = db.supir.find_one({"no_sim": no_sim_baru})
                if duplikat:
                    print("No SIM sudah digunakan oleh supir lain.")
                else:
                    db.supir.update_one(
                        {"id_supir": self.id_supir},
                        {"$set": {"no_sim": no_sim_baru}}
                    )
                    print("No Identitas berhasil diperbarui.")
                input("\nTekan ENTER untuk kembali...")

            elif opt == "5":
                no_telp_baru = input("Masukkan No Telepon Baru: ")
                db.supir.update_one(
                    {"id_supir": self.id_supir},
                    {"$set": {"no_telp": no_telp_baru}}
                )
                print("No Telepon berhasil diperbarui.")
                input("\nTekan ENTER untuk kembali...")

            elif opt == "0":
                del self.id_supir  
                break
            else:
                print("Opsi tidak valid!")
                input("Tekan ENTER untuk kembali...")

    def hapus_supir(self, dua_digit_supir): 
        template_id = "S1234563"
        self.id_supir = template_id + dua_digit_supir

        supir = self.supir.find_one({"id_supir": self.id_supir})
        if not supir:
            print(f"ID supir {self.id_supir} tidak ditemukan!\n")
            return
        
        konfirmasi = input(f"Apakah Anda yakin ingin menghapus supir {supir['nama']}? (y/n): ").lower()
        if konfirmasi == 'y':
            self.supir.delete_one({"id_supir": self.id_supir})
            print(f"Supir dengan ID {self.id_supir} berhasil dihapus.\n")
        else:
            print("Penghapusan dibatalkan.\n")
    
    def daftar_sewa(self):
        os.system('cls')
        print("\n============== Sewa Kendaraan ==============")
        while True:
            dua_digit_sewa = input("Masukkan 2 digit ID Sewa: ")
            if len(dua_digit_sewa) != 2 or not dua_digit_sewa.isdigit():
                print("ID harus 2 digit angka!\n")
                continue
            
            template_id_sewa = "SE123455"
            id_sewa = template_id_sewa + dua_digit_sewa
            
            # Validasi id pelanggan
            if db.sewa.find_one({"id_sewa": id_sewa}):
                print("ID Sewa sudah terdaftar!\n")
                continue
            else:
                break
                
        while True:
            dua_digit_pelanggan = input("Masukkan ID Pelanggan: ")
            template_id = "P1234561"
            id_pelanggan = template_id + dua_digit_pelanggan
            pelanggan = db.pelanggan.find_one({"id_pelanggan": id_pelanggan})
            if pelanggan:
                break
            else:
                print("Pelanggan tidak ditemukan!")
                break

        while True:
            plat_nomor = input("Masukkan Plat Nomor Kendaraan: ")
            kendaraan = db.kendaraan.find_one({"plat_nomor": plat_nomor})
            if not kendaraan:
                print("Kendaraan tidak ditemukan!")
            elif kendaraan.get("status") == "Tidak Tersedia":
                print("Kendaraan ini sedang di sewa! Pilih kendaraan lain.")
            else:
                with_supir = input("Apakah Anda ingin menggunakan Supir(y/n)? ")
                if with_supir == 'y':
                    while True:
                        supir = db.supir.find_one({"plat_nomor": plat_nomor})
                        if not supir:
                            print("Kendaraan ini tidak memiliki supir.")
                        else:
                            id_supir = supir['id_supir']
                            break
                break
        
        while True:
            durasi_sewa = input("Pilih Durasi Sewa (Harian/Mingguan): ").lower()
            if durasi_sewa in ["harian", "mingguan"]:
                break
            else:
                print("Durasi tidak valid! Pilih 'harian' atau 'mingguan'.")        

        while True:
            tanggal_ambil = input("Masukkan Tanggal Ambil (DD-MM-YYYY): ")
            tanggal_kembali = input("Masukkan Tanggal Kembali (DD-MM-YYYY): ")

            if tanggal_kembali > tanggal_ambil:
                break
            else:
                print("Tanggal Kembali harus setelah Tanggal Ambil!")

        while True:
            try:
                harga_sewa = int(input("Masukkan Harga Sewa: "))
                break
            except ValueError:
                print("Harga harus berupa angka!")

        data_sewa = {
            "id_sewa": id_sewa,
            "id_pelanggan": id_pelanggan,
            "plat_nomor": plat_nomor,
            "id_supir": id_supir if with_supir == "y" else None,
            "durasi_sewa": durasi_sewa,
            "tanggal_ambil": tanggal_ambil,
            "tanggal_kembali": tanggal_kembali,
            "harga": harga_sewa
        }

        self.sewa.insert_one(data_sewa)

        self.kendaraan.update_one(
            {"plat_nomor": plat_nomor},
            {"$set": {"status": "Tidak Tersedia"}}
        )

        if with_supir == 'y':
            self.supir.update_one(
                {"id_supir": id_supir},
                {"$set": {"status": "Tidak Tersedia"}}
            )

        print(f"Sewa berhasil!")

    def daftar_pembayaran(self):
        os.system('cls')
        print("\n================ Pembayaran ================")
        while True:
            dua_digit_bayar = input("Masukkan 2 digit ID Pembayaran: ")
            if len(dua_digit_bayar) != 2 or not dua_digit_bayar.isdigit():
                print("ID harus 2 digit angka!\n")
                continue
            
            template_id = "PE123456"
            id_pembayaran = template_id + dua_digit_bayar
            
            # Validasi id pelanggan
            if self.pembayaran.find_one({"id_pembayaran": id_pembayaran}):
                print("ID Pembayaran sudah terdaftar!\n")
                continue
            else:
                break

        while True:
            dua_digit_karyawan = input("Masukkan ID Karyawan: ")
            template_id_karyawan = "K1234562"
            id_karyawan = template_id_karyawan + dua_digit_karyawan
            karyawan = db.karyawan.find_one({"id_karyawan": id_karyawan})
            if not karyawan:
                print("Karyawan tidak ditemukan!")
            else:
                break

        while True:
            dua_digit_pelanggan = input("Masukkan ID Pelanggan: ")
            template_id = "P1234561"
            id_pelanggan = template_id + dua_digit_pelanggan
            pelanggan = db.pelanggan.find_one({"id_pelanggan": id_pelanggan})
            if not pelanggan:
                print("Pelanggan tidak ditemukan!")
            else:
                break

        while True:
            dua_digit_sewa = input("Masukkan ID Sewa: ")
            template_id_sewa = "SE123455"
            id_sewa = template_id_sewa + dua_digit_sewa
            sewa = db.sewa.find_one({"id_sewa": id_sewa})
            if not sewa:
                print("ID Sewa tidak ditemukan!")
            else:
                break

        tanggal_bayar = input("Masukkan tanggal pembayaran: ")

        while True:
            try:
                jumlah_bayar = int(input("Masukkan jumlah pembayaran: "))
                break
            except ValueError:
                print("Jumlah Pembayaran harus berupa angka!")

        metode_pembayaran = input("Masukkan metode pembayaran: ")

        data_pembayaran = {
            "id_pembayaran": id_pembayaran,
            "id_karyawan": id_karyawan,
            "id_pelanggan": id_pelanggan,
            "id_sewa": id_sewa,
            "tgl_pembayaran": tanggal_bayar,
            "jumlah_bayar": jumlah_bayar,
            "metode_pembayaran": metode_pembayaran
        }

        self.pembayaran.insert_one(data_pembayaran)
        print(f"Pembayaran berhasil!")

    def buat_riwayat_pendapatan(self):
        os.system('cls')
        print("============ Riwayat Pendapatan ============")
        while True:
            dua_digit_pendapatan = input("Masukkan 2 digit ID Riwayat Pendapatan: ")
            if len(dua_digit_pendapatan) != 2 or not dua_digit_pendapatan.isdigit():
                print("ID harus 2 digit angka!\n")
                continue
            
            template_id = "PN123453"
            id_pendapatan = template_id + dua_digit_pendapatan
            
            if self.riwayatpendapatan.find_one({"id_pendapatan": id_pendapatan}):
                print("ID Riwayat Pendapatan sudah terdaftar!\n")
                continue
            else:
                break

        while True:
            dua_digit_karyawan = input("Masukkan ID Karyawan yang bertugas: ")
            template_id_karyawan = "K1234562"
            id_karyawan = template_id_karyawan + dua_digit_karyawan
            karyawan = db.karyawan.find_one({"id_karyawan": id_karyawan})
            if not karyawan:
                print("Karyawan tidak ditemukan!")
            else:
                break

        tgl_riwayat = input("Masukkan Tanggal Riwayat (DD-MM-YYYY): ")

        
        pembayaran_data = list(db.pembayaran.aggregate([{"$match": {"tgl_pembayaran": tgl_riwayat}}]))
        jumlah_transaksi = len(pembayaran_data)

        total_pendapatan = sum(int(data.get("jumlah_bayar", 0)) for data in pembayaran_data)

        data_riwayat = {
        "id_pendapatan": id_pendapatan,
        "id_karyawan": id_karyawan,
        "tgl_riwayat": tgl_riwayat,
        "jumlah_transaksi": jumlah_transaksi,
        "total_pendapatan": total_pendapatan
        }
    
        self.riwayatpendapatan.insert_one(data_riwayat)
        print(f"Riwayat Pendapatan berhasil dibuat!")

    def tampilkan_riwayat_pendapatan (self):
        print("=========== Data Riwayat Pendapatan ===========")
        i = 0
        for data in self.riwayatpendapatan.find():
            i += 1
            print("ID Pendapatan\t: ", data["id_pendapatan"])
            print("ID Karyawan\t: ", data["id_karyawan"])
            print("Tanggal Riwayat\t: ", data["tgl_riwayat"])
            print("Jumlah Transaksi: ", data["jumlah_transaksi"])
            print("Total Pendapatan: ", data["total_pendapatan"], "\n")

db = DatabaseConnection()