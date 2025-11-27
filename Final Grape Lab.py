import os
import datetime
import pandas as pd
from tabulate import tabulate
import qrcode
import time

File_Produk = "Data Produk.csv"
File_Struk = "Data Struk.csv"
File_User = "Data User.csv"

produk_awal = {
    "Produk": ["Jus Anggur", "Sirup Anggur", "Selai Anggur", "Pudding Anggur", "Ice Cream Anggur"],
    "Stok": [45, 57, 55, 50, 85],
    "Harga_Satuan(Rp)": [14000, 21000, 93000, 8000, 7000],
}

if not os.path.exists(File_Produk):
    df_awal = pd.DataFrame(produk_awal)
    df_awal.to_csv(File_Produk, index=False)

user_awal = {
    "Username": ["Joko", "Siti"],
    "Password": ["Joko1990", "Siti123"],
    "Role": ["Penjual", "Pembeli"]
}

if not os.path.exists(File_User):
    df_awal_user = pd.DataFrame(user_awal)
    df_awal_user.to_csv(File_User, index=False)

# FUNGSI TAMBAHAN UNTUK USER
def baca_data_user():
    try:
        df_user = pd.read_csv(File_User)
        users_dict = {}
        for index, row in df_user.iterrows():
            users_dict[row['Username']] = {
                'Password': row['Password'],
                'Role': row['Role']
            }
        return users_dict
    except FileNotFoundError:
        print("⚠️ File Data User.csv belum ditemukan!")
        return {}


# BACA / TAMPILKAN DATA USER
def tampilkan_data_user():
    header()
    print("\n============================================================")
    print(">                   👥 DATA SEMUA USER 👥                  <")
    print("============================================================")
    
    try:
        df_user = pd.read_csv(File_User)
        if df_user.empty:
            print("Tidak ada data user terdaftar.")
            return

        df_display = df_user.reset_index().rename(columns={'index': 'Index'})
        print(tabulate(df_display, headers='keys', tablefmt='fancy_grid', showindex=False))
    except FileNotFoundError:
        print("⚠️ File Data User.csv belum ditemukan!")


# TAMBAH DATA USER (PEMBELI)
def tambah_user():
    header()
    print("\n============================================================")
    print(">                  📝 DAFTAR AKUN PEMBELI 🛍️                <")
    print("============================================================")
    
    username = input("Masukkan Username baru: ")
    password = input("Masukkan Password baru: ")
     
    role = "Pembeli"
   
    try:
        df_user = pd.read_csv(File_User)
        if username in df_user["Username"].values:
            print(f"\n❌ Gagal! Username '{username}' sudah digunakan.")
            return

        df_user = pd.concat([
            df_user,
            pd.DataFrame({
                "Username": [username],
                "Password": [password],
                "Role": [role]
            })
        ], ignore_index=True)

        df_user.to_csv(File_User, index=False)
        print(f"\n✅ User '{username}' dengan Role '{role}' berhasil ditambahkan!")
    except FileNotFoundError:
        print("\n⚠️ File Data User.csv tidak ditemukan!")


# HAPUS DATA USER
def hapus_user():
    header()
    print("\n============================================================")
    print(">                      🗑️ HAPUS USER 🗑️                      <")
    print("============================================================")
    
    try:
        df_user = pd.read_csv(File_User)
        
        if df_user.empty:
            print("Tidak ada data user untuk dihapus.")
            return
            
        df_display = df_user.reset_index().rename(columns={'index': 'Index'})
        print(tabulate(df_display, headers='keys', tablefmt='fancy_grid', showindex=False))
        
        if len(df_user) <= 1:
            print("\n❌ Penghapusan gagal! Minimal harus ada satu user tersisa di sistem.")
            return

        inputan = int(input("\nPilih Index user yang akan dihapus : "))

        if inputan < 0 or inputan >= len(df_user):
            print("\n❌ Index tidak valid!")
            return

        user_dihapus = df_user.iloc[inputan]["Username"]
        
        df_user = df_user.drop(inputan)
        df_user = df_user.reset_index(drop=True)
        df_user.to_csv(File_User, index=False)
        
        print(f"\n✅ User '{user_dihapus}' berhasil dihapus.")
        
    except ValueError:
        print("❌ Input tidak valid. Pastikan index adalah angka.")
    except FileNotFoundError:
        print("⚠️ File Data User.csv tidak ditemukan!")


# HEADER
def header():
    os.system('cls')
    print("╔══════════════════════════════════════════════════════════╗")
    print("║ >>>     🍇    🍇    🍇 GRAPE  LAB 🍇    🍇    🍇     <<< ║")
    print("╚══════════════════════════════════════════════════════════╝")


# BACA / TAMPILKAN DATA PRODUK
def baca_data():
    try:
        df = pd.read_csv(File_Produk)
        df_display = df.reset_index().rename(columns={'index': 'Index'})
        print(tabulate(df_display, headers='keys', tablefmt='fancy_grid', showindex=False))
    except FileNotFoundError:
        print("⚠️ File Data Produk.csv belum ditemukan!")


# TAMBAH DATA PRODUK
def tambah_data():
    header()
    print("\n============================================================")
    print(">                    ➕ TAMBAH DATA ➕                     <")
    print("============================================================")
    produk = input("Masukkan nama produk : ")
    try:
        stok = int(input("Masukkan stok produk : "))
        harga = int(input("Masukkan harga satuan (Rp) : "))
    except ValueError:
        print("\n❌ Input jumlah dan harga harus berupa angka!")
        return

    try:
        df = pd.read_csv(File_Produk)
        df = pd.concat([
            df,
            pd.DataFrame({
                "Produk": [produk],
                "Stok": [stok],
                "Harga_Satuan(Rp)": [harga],
            })
        ], ignore_index=True)

        df.to_csv(File_Produk, index=False)
        print("\n✅ Data berhasil ditambahkan")
    except FileNotFoundError:
        print("\n⚠️ File Data Produk.csv tidak ditemukan!")


# UBAH DATA PRODUK
def ubah_data():
    header()
    baca_data()
    print("\n============================================================")
    print(">                      ✏️ UBAH DATA ✏️                       <")
    print("============================================================")
    try:
        inputan = int(input("Pilih index data yang akan diubah : "))
        
        df = pd.read_csv(File_Produk)
        
        if inputan < 0 or inputan >= len(df):
            print("\n❌ Index tidak valid!")
            return
        
        produk = input("Masukkan nama produk : ")
        stok = int(input("Masukkan stok produk : "))
        harga = int(input("Masukkan harga satuan (Rp) : "))

        df.iloc[inputan, 0] = produk
        df.iloc[inputan, 1] = stok
        df.iloc[inputan, 2] = harga
        df.to_csv(File_Produk, index=False)
        print("\n✅ Data berhasil diubah")
    except ValueError:
        print("❌ Input tidak valid. Pastikan index dan input lain adalah angka.")


# HAPUS DATA PRODUK
def hapus_data():
    header()
    baca_data()
    print("\n============================================================")
    print(">                  🗑️ HAPUS DATA  PRODUK 🗑️                  <")
    print("============================================================")
    
    try:
        inputan = int(input("Pilih index yang akan dihapus : "))
        df = pd.read_csv(File_Produk)
        
        if inputan < 0 or inputan >= len(df):
            print("\n❌ Index tidak valid!")
            return
        
        df = df.drop(inputan)
        df = df.reset_index(drop=True)
        df.to_csv(File_Produk, index=False)
        print("\n✅ Data berhasil dihapus")
    except ValueError:
        print("❌ Input tidak valid. Pastikan index adalah angka.")


# Rekap Pembayaran (Cash vs QRIS)
def riwayat_struk():
    header()
    print("\n============================================================")
    print(">                📜 RIWAYAT DATA STRUK 📜                  <")
    print("============================================================")
    
    try:
        df = pd.read_csv(File_Struk)
        if df.empty:
            print("Belum ada data transaksi.")
            return

        print(tabulate(df, headers='keys', tablefmt='fancy_grid', showindex=False))
    
    except FileNotFoundError:
        print("⚠️Belum ada data transaksi")


# TRANSAKSI PEMBELIAN
def transaksi_pembeli(user):
    header()
    try:
        df = pd.read_csv(File_Produk)
        baca_data()
        print("\n============================================================")
        print(">                🛒 TRANSAKSI PEMBELIAN 🛒                 <")
        print("============================================================")
        keranjang = []
        transaksi_berhasil = False
 
        while True:
            # INPUT INDEX NAMA PRODUK
            try:
                index_produk = int(input("Masukkan INDEX produk yang ingin dibeli : "))
            except ValueError:
                print("❌ ERROR: Input harus berupa ANGKA (Nomor Index)!")
                continue
            
            if index_produk < 0 or index_produk >= len(df):
                print("❌ Index tidak ditemukan! Silakan cek tabel lagi.")
                continue

            produk = df.iloc[index_produk]["Produk"]
            stok_saat_ini = int(df.iloc[index_produk]["Stok"])
            harga_satuan = int(df.iloc[index_produk]["Harga_Satuan(Rp)"])
            
            # MEMASUKKAN JUMLAH PRODUK YANG INGIN DI BELI
            try:
                jumlah = int(input("Masukkan jumlah produk : "))
                if jumlah <= 0:
                    print("❌ Jumlah harus lebih dari 0")
                    continue
            except ValueError:
                print("❌ Jumlah harus berupa angka")
                continue
            
            if jumlah > stok_saat_ini:
                print(f"⚠️ Stok tidak mencukupi! Stok {produk} hanya tinggal: {stok_saat_ini}")
                continue
            
            df.loc[df["Produk"] == produk, "Stok"] -= jumlah
            total = harga_satuan * jumlah
            keranjang.append([user, produk, jumlah, harga_satuan, total])
            transaksi_berhasil = True
            
            print("✅ Produk berhasil dimasukkan keranjang.")

            # KONFIRMASI LANJUT BELANJA [y/t]
            while True: 
                tanya = input("\nApakah ingin memesan produk lagi? [y/t] : ").lower()
                if tanya == 't':
                    break
                elif tanya == 'y':
                    break 
                else:
                    print("❌ Input tidak valid! Harap masukkan 'y' (ya) atau 't' (tidak).")
            
            # Keluar dari loop pemesanan utama jika jawabannya 't'
            if tanya == 't':
                break
            
        if transaksi_berhasil:
            df.to_csv(File_Produk, index=False)
                
        if not keranjang:
            print("\n⚠️ Tidak ada barang, transaksi dibatalkan.")
            return
        
        # NOMOR STRUK
        no_struk = 1
        if os.path.exists(File_Struk):
            try:
                df_cek_struk = pd.read_csv(File_Struk)
                if not df_cek_struk.empty and "No_Struk" in df_cek_struk.columns:
                    last_no = df_cek_struk.iloc[-1]["No_Struk"]
                    no_struk = int(last_no) + 1
            except:
                pass
        
        df_struk = pd.DataFrame(keranjang, columns=["Pelanggan", "Produk", "Jumlah", "Harga_Satuan(Rp)", "Total(Rp)"])
        total_belanja = df_struk["Total(Rp)"].sum()
        
        # WAKTU PEMBELIAN
        waktu = datetime.datetime.now()
        waktu_str = waktu.strftime("%Y-%m-%d %H:%M:%S")

        # DISKON
        if total_belanja > 150000:
            diskon = 0.15 * total_belanja
            total_akhir = total_belanja - diskon
            print(f"\n🌟🌟🌟 SELAMAT! 🌟🌟🌟 \nAnda mendapat diskon 15% sebesar Rp{diskon:,.0f}")
        else:
            diskon = 0
            total_akhir = total_belanja
        
        # MENU METODE PEMBAYARAN
        print("\n============================================================")
        print(">              💳 PILIH METODE PEMBAYARAN 💳               <")
        print("============================================================")
        print("1. 💵 Tunai (Cash)")
        print("2. 📱 QRIS (Scan QR)")
        
        while True:
            try:
                pilih_bayar = int(input("Pilih metode (1/2): "))
                
                # TUNAI
                if pilih_bayar == 1:
                    metode_bayar = "Tunai"
                    break
                
                # QRIS
                elif pilih_bayar == 2:
                    metode_bayar = "QRIS"
                    
                    print("\n🔄 Sedang membuat QR Code QRIS...")
                    time.sleep(1)
                    
                    data_qr = f"GRAPELAB-PAYMENT:{total_akhir}"
                    qr = qrcode.QRCode()
                    qr.add_data(data_qr)
                    qr.print_ascii()
                    
                    print(f"Total Tagihan: Rp{total_akhir:,.0f}")
                    input("✅ Silakan Scan QR di atas. Tekan Enter jika pembayaran selesai")
                    print("verifikasi pembayaran...", end="")
                    time.sleep(1.5)
                    print(" SUKSES! 🚀")
                    break
                else:
                    print("❌ Pilihan tidak valid.")
            except ValueError:
                print("❌ Masukkan angka 1 atau 2.")

        # STRUK 
        print("\n============================================================")
        print(">                  🧾 STRUK  PEMBELIAN 🧾                  <")
        print("============================================================")
        print(f"No. Struk       : {no_struk}")
        print(f"Waktu Transaksi : {waktu_str}")
        print(f"Pelanggan       : {user}")
        print(f"Metode Bayar    : {metode_bayar}")
        print("=" * 60)
        
        print(f"{'Produk':<22}{'Qty':<6}{'Harga(Rp)':>13}{'Total(Rp)':>15}")
        print("-" * 60)
        
        for index, row in df_struk.iterrows():
            nama_produk = row['Produk']
            
            qty = row['Jumlah']
            harga = row['Harga_Satuan(Rp)']
            total_item = row['Total(Rp)']
            
            print(f"{nama_produk:<22}{qty:<6}{harga:>13,.0f}{total_item:>15,.0f}")
            
        print("=" * 60)
        
        print(f"{'Subtotal':<41}{total_belanja:>15,.0f}")
        
        if diskon > 0:
            print(f"{'Diskon (15%)':<41}{int(diskon):>15,.0f}")
            
        print("=" * 60)
        print(f"{'TOTAL BAYAR':<41}{total_akhir:>15,.0f}")
        print("=" * 60)
        print(f"{'Terima Kasih Telah Berbelanja!':^60}")
        print("=" * 60)

        df_struk["No_Struk"] = no_struk
        df_struk["Tanggal"] = waktu_str
        df_struk["Diskon(Rp)"] = diskon
        df_struk["Total_Bayar(Rp)"] = total_akhir
        df_struk["Metode_Bayar"] = metode_bayar

        cols = ["No_Struk", "Tanggal", "Pelanggan", "Produk", "Jumlah", "Harga_Satuan(Rp)", "Total(Rp)", "Diskon(Rp)", "Total_Bayar(Rp)", "Metode_Bayar"]
        df_struk = df_struk[cols]
        
        if not os.path.exists(File_Struk):
            df_struk.to_csv(File_Struk, index=False)
        else:
            df_struk.to_csv(File_Struk, mode="a", index=False, header=False)

        print("\n✅ Transaksi berhasil disimpan!!!")
    except Exception as e:
        print(f"❌ Terjadi kesalahan saat transaksi: {e}")


# MENU PENJUAL
def menu_penjual():
    while True:
        header()
        print("\n============================================================")
        print(">         📦 MENU PENJUAL (INVENTORY MANAGEMENT) 📦        <")
        print("============================================================")
        
        print("1. ➕ Tambah Data Produk")
        print("2. 📋 Tampilkan Data Produk")
        print("3. ✏️ Ubah Data Produk")
        print("4. 🗑️ Hapus Data Produk")
        print("5. 👤 Tampilkan Data User")
        print("6. ❌ Hapus Data User")
        print("7. 📜 Lihat Riwayat Data Struk")
        print("0. 🔙 Kembali ke Menu Utama")

        try:
            pilihan = int(input("Pilih Menu (1/2/3/4/5/6/7/0): "))
        except ValueError:
            print("\n❌ Input tidak valid!")
            input("Tekan Enter untuk lanjut")
            continue
            
        if pilihan == 1:
            header()
            try:
                tambah_data()
            except Exception as e:
                print(f"❌ Kesalahan input data: {e}")
            input("\nTekan enter untuk kembali")
        elif pilihan == 2:
            header()
            baca_data()
            input("\nTekan enter untuk kembali")
        elif pilihan == 3:
            header()
            ubah_data()
            input("\nTekan enter untuk kembali")
        elif pilihan == 4:
            header()
            hapus_data()
            input("\nTekan enter untuk kembali")
        elif pilihan == 5:
            header()
            tampilkan_data_user()
            input("\nTekan enter untuk kembali")
        elif pilihan == 6:
            header()
            hapus_user()
            input("\nTekan enter untuk kembali")
        elif pilihan == 7:
            riwayat_struk()
            input("\nTekan enter untuk kembali")
        elif pilihan == 0:
            print("\n🔙 Kembali ke Menu Utama")
            break
        else:
            print("\n❌ Pilihan tidak valid!")
            input("Tekan Enter untuk lanjut")


# MENU PEMBELI
def menu_pembeli(user):
    while True:
        header()
        print("\n============================================================")
        print(">             🛍️ MENU PEMBELI  (CUSTOMER AREA) 🛍️            <")
        print("============================================================")
        
        print("1. 📋 Lihat Daftar Produk")
        print("2. 🛒 Lakukan Transaksi Pembelian")
        print("0. 🔙 Kembali ke Menu Utama")

        try:
            pilihan = int(input("\nPilih Menu (1/2/0): "))
        except ValueError:
            print("\n❌ Input tidak valid! Harap masukkan angka 1, 2, atau 0.")
            input("Tekan Enter untuk lanjut")
            continue

        if pilihan == 1:
            header()
            baca_data()
            input("\nTekan Enter untuk kembali ke menu pembeli")
        elif pilihan == 2:
            header()
            transaksi_pembeli(user)
            input("\nTekan Enter untuk kembali ke menu pembeli")
        elif pilihan == 0:
            print("\n🔙 Kembali ke Menu Utama")
            break
        else:
            print("\n❌ Pilihan tidak valid!")
            input("Tekan Enter untuk lanjut")


# MENU UTAMA
def main():
    while True:
        users = baca_data_user()
        os.system('cls')
        header()
        print("\nSelamat datang di 🍇 GRAPE LAB 🍇! 👋")
        print("\n1. 🔑 Login")
        print("2. 📝 Sign Up (Pembeli)")
        print("0. 🚪 Keluar")
        
        try:
            pilihan = int(input("Pilih Menu (1/2/0) : "))
        except ValueError:
            print("\n❌ Input tidak valid! masukkan angka 1, 2, atau 0")
            input("Tekan Enter untuk lanjut")
            continue

        # LOGIN
        if pilihan == 1:
            header()
            print("\n>>>>> [ 🔑 LOGIN SEBAGAI 👤 ] <<<<<")
            print("1. Login sebagai Penjual 📦 ")
            print("2. Login sebagai Pembeli 🛍️ ")
            print("0. Kembali 🔙")
            
            try:
                pilihan_role = int(input("Pilih Peran (1/2/0) : "))
            except ValueError:
                print("\n❌ Input tidak valid! Masukkan angka 1, 2, atau 0.")
                input("Tekan Enter untuk lanjut")
                continue
            
            if pilihan_role == 0:                 
                continue                          

            if pilihan_role == 1:                
                role_pilihan = "Penjual"          
            elif pilihan_role == 2:               
                role_pilihan = "Pembeli"          
            else:                                
                print("\n❌ Pilihan peran tidak valid!") 
                input("Tekan Enter untuk kembali")
                continue                          

            user = input(f"Masukkan username {role_pilihan} : ") 
            password = input(f"Masukkan password {role_pilihan} : ") 
            
            login_berhasil = False               
            if user in users:                     
                if users[user]['Password'] == password and users[user]['Role'] == role_pilihan:
                    login_berhasil = True        
            
            if login_berhasil:                  
                print(f"\n✅ Login berhasil sebagai {role_pilihan.upper()}!")
                input("Tekan Enter untuk lanjut")
                
                if role_pilihan.lower() == "penjual": 
                    menu_penjual()                
                elif role_pilihan.lower() == "pembeli":
                    menu_pembeli(user)           
            else:                                
                print("\n❌ Login gagal! Username, password, atau login sebagai salah.")
                input("Tekan Enter untuk kembali") 
            
        # SIGN UP
        elif pilihan == 2:                        
            tambah_user()                        
            input("\nTekan Enter untuk kembali ke menu utama") 

        # KELUAR
        elif pilihan == 0:                       
            print("\nTerima Kasih telah menggunakan 🍇 GRAPE LAB 🍇. Sampai jumpa! 👋")
            break                                 
        else:                                     
            print("\n❌ Pilihan tidak valid!")    
            input("Tekan Enter untuk kembali")    
main()