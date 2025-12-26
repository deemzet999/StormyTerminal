------ ( ʀᴇᴀᴅᴍᴇ ᴄᴏɴᴛᴇɴᴛ : sᴛᴏʀᴍʏ ᴀʀᴄʜ )

# **STORMY ARCH TERMINAL** ⚡

> **Custom Terminal yang Bikin Command Line Jadi Keren Kayak Hacker!**  
> *Dibuat oleh DeemZetz untuk yang bosin sama terminal biasa-biasa aja.*

---

## **🎯 APA ITU STORMY ARCH?**

**Stormy Arch** adalah customisasi terminal yang bakal ngubah terminal lo dari yang biasa-biasa aja jadi keren kayak di film hacker. Dengan prompt custom, system info yang informatif, dan desain yang eye-catching, terminal lo bakal jadi tools favorit buat ngoding, hacking, atau sekadar gaya-gayaan.

### **✨ FITUR UTAMA:**
- ✅ **Prompt Kustom** - Format DeemZetz yang unik dan berwarna
- ✅ **System Info** - Tampilan info system yang komplit dan stylish
- ✅ **Command Alias** - Shortcut command buat workflow lebih cepat
- ✅ **Auto Welcome** - Tampilan keren setiap buka terminal baru
- ✅ **Cross Platform** - Support Linux, Arch Linux, dan Termux (Android)

---

## **🚀 INSTALASI SUPER CEPAT**

### **Untuk Linux/Arch:**
```bash
# Download dan install satu command!
curl -s https://raw.githubusercontent.com/DeemZetz/stormy-arch/main/install.py | python3
```

### **Untuk Termux (Android):**
```bash
# Di Termux, jalankan:
pkg install python -y && curl -s https://raw.githubusercontent.com/DeemZetz/stormy-arch/main/install.py | python
```

### **Manual Install:**
```bash
# 1. Clone repo
git clone https://github.com/DeemZetz/stormy-arch.git

# 2. Run installer
cd stormy-arch
python3 installer.py
```

---

## **🖥️ TAMPILAN PREVIEW**

```
╭───── ( DeemZetz )
╰───→ (archlinux)@deemzetz [14:30:45]
❯ 

╔══════════════════════════════════════╗
║          SYSTEM INFORMATION          ║
╚══════════════════════════════════════╝

• User     : deemzetz
• Host     : archlinux
• OS       : Arch Linux
• IP       : 192.168.1.100
• Time     : 14:30:45
• Uptime   : 2 hours, 15 minutes
```

---

## **⚡ COMMAND YANG TERSEDIA**

Setelah install, lo bisa pake command berikut:

| Command | Deskripsi | Contoh |
|---------|-----------|--------|
| `stormy` | Tampilkan system info lengkap | `stormy` |
| `stormy ip` | Cek IP address | `stormy ip` |
| `stormy time` | Cek waktu sekarang | `stormy time` |
| `stormy clear` | Clear terminal screen | `stormy clear` |
| `cls` | Alias untuk clear screen | `cls` |
| `myip` | Cek IP public | `myip` |
| `systime` | Cek system time | `systime` |

---

## 🛠️ **CUSTOMIZATION**

Mau modif tampilan? Gampang! Edit file `~/.stormy_arch.py`:

```python
# Ubah nama di prompt
PS1 = "\n╭───── ( DeemZetz )"  # Ganti "DeemZetz" dengan nama lo

# Ubah warna
COLORS = {
    'prompt': '\033[1;36m',    # Cyan
    'name': '\033[1;35m',      # Magenta  
    'user': '\033[1;32m',      # Hijau
    'time': '\033[1;33m',      # Kuning
}
```

---

## **🔧 UNINSTALL**

Kalo gak cocok, uninstall gampang banget:

```bash
# 1. Hapus dari .bashrc
sed -i '/STORMY ARCH/,/STORMY ARCH END/d' ~/.bashrc

# 2. Hapus file
rm -f ~/.stormy_arch.py ~/.stormy_wrapper.sh

# 3. Reload terminal
source ~/.bashrc
```

---

## **📁 STRUKTUR FILE**

```
~/.stormy_arch.py          # Main Python script
~/.stormy_wrapper.sh       # Bash wrapper functions  
~/.bashrc                  # Modified untuk auto-load
```

---

## **🎮 FITUR TERMUX SPECIAL**

Khusus buat pengguna Termux, ada fitur tambahan:
- ✅ **Battery Info** - Tampilkan persentase baterai
- ✅ **Android Version** - Info versi Android
- ✅ **Termux Optimized** - Command yang dioptimalkan buat Android

---

## **🐛 TROUBLESHOOTING**

### **Problem: Prompt gak berubah**
```bash
# Solusi: Force reload
source ~/.bashrc
# atau
exec bash
```

### **Problem: Warna gak muncul**
```bash
# Enable color support
export TERM=xterm-256color
```

### **Problem: Command 'stormy' not found**
```bash
# Manual load wrapper
source ~/.stormy_wrapper.sh
```

---

## **🔄 UPDATE**

Update ke versi terbaru:
```bash
stormy update
# atau
python3 ~/.stormy_arch.py --update
```

---

## **🌟 CREDITS**

**Dibuat dengan ❤️ oleh:**
- **DeemZetz** - Creator & Maintainer
- **Stormy Arch Team** - Contributors

**Special Thanks:**
- Arch Linux Community
- Termux Developers
- Semua yang udah pake dan kasih feedback

---

## **📄 LICENSE**

MIT License - Bebas dipake, dimodif, didistribusin.  
Yang penting jangan lupa credits ya!

---

## **🤝 CONTRIBUTE**

Mau kontribusi? Buka PR atau issue di GitHub:
```
https://github.com/DeemZetz/stormy-arch
```

Atau langsung contact:
- **Telegram**: @DeemZetz
- **Email**: deemzetz@stormyarch.dev

---

## **💬 QUOTE OF THE DAY**

> *"Terminal yang keren bukan yang complicated, tapi yang bikin produktif dan enak dipandang."*  
> **- DeemZetz, Creator Stormy Arch**

---

### **🎉 SELAMAT MENCOBA!**

Kalo ada masalah atau mau request fitur, jangan sungkan buat contact!  
**Happy Hacking!** 🚀

---

**⭐ Jangan lupa kasih star di GitHub kalo lo suka!**  
**🐦 Follow buat update terbaru!**

---
*Last Updated: December 2024*  
*Version: 2.0 Stormy Edition*
