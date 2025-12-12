import smtplib
import imaplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.utils import formataddr, formatdate
import socket

# Data akun email dan server
username = "sq1@hizet.my.id"
password = "passwordemail123"
smtp_server = "mail.hizet.my.id"
smtp_port = 465
imap_server = "mail.hizet.my.id"
imap_port = 993

# Data email
pengirim = username
pengirim_nama = "Hizet Support Team"
penerima = "taufikhizet1350@gmail.com"
penerima_nama = "Valued Customer"
subject = "System Notification - Email Configuration Test"

# Isi pesan yang profesional dengan format HTML
isi_pesan_html = """
<html>
  <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
    <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
      <h2 style="color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px;">
        Email Configuration Test
      </h2>
      
      <p>Dear Valued Customer livezet1,</p>
      
      <p>This is an automated test message to verify that our email system is configured correctly and functioning as expected.</p>
      
      <div style="background-color: #f8f9fa; padding: 15px; border-left: 4px solid #3498db; margin: 20px 0;">
        <p style="margin: 0;"><strong>Test Details:</strong></p>
        <ul style="margin-top: 10px;">
          <li>Server: mail.hizet.my.id</li>
          <li>Status: Active</li>
          <li>Protocol: SMTP with SSL/TLS</li>
        </ul>
      </div>
      
      <p>If you received this message, it confirms that our email delivery system is working properly.</p>
      
      <p>Should you have any questions or concerns, please don't hesitate to contact our support team.</p>
      
      <div style="margin-top: 30px; padding-top: 20px; border-top: 1px solid #ddd;">
        <p style="margin: 5px 0;"><strong>Best regards,</strong></p>
        <p style="margin: 5px 0;">Hizet Support Team</p>
        <p style="margin: 5px 0; color: #666; font-size: 0.9em;">sq1@hizet.my.id</p>
      </div>
      
      <div style="margin-top: 30px; padding: 15px; background-color: #f8f9fa; font-size: 0.85em; color: #666;">
        <p style="margin: 0;">This is an automated message. Please do not reply directly to this email.</p>
      </div>
    </div>
  </body>
</html>
"""

# Versi plain text sebagai fallback
isi_pesan_plain = """
Dear Valued Customer,

This is an automated test message to verify that our email system is configured correctly and functioning as expected.

Test Details:
- Server: mail.hizet.my.id
- Status: Active
- Protocol: SMTP with SSL/TLS

If you received this message, it confirms that our email delivery system is working properly.

Should you have any questions or concerns, please don't hesitate to contact our support team.

Best regards,
Hizet Support Team
sq1@hizet.my.id

---
This is an automated message. Please do not reply directly to this email.
"""

# Membuat struktur email dengan headers profesional
msg = MIMEMultipart('alternative')
msg["From"] = formataddr((pengirim_nama, pengirim))
msg["To"] = formataddr((penerima_nama, penerima))
msg["Subject"] = subject
msg["Date"] = formatdate(localtime=True)
msg["Message-ID"] = f"<{socket.gethostname()}.{formatdate(localtime=True)}@hizet.my.id>"
msg["X-Mailer"] = "Hizet Mail System 1.0"
msg["X-Priority"] = "3"
msg["Reply-To"] = formataddr((pengirim_nama, pengirim))

# Attach kedua versi (plain text dan HTML)
part1 = MIMEText(isi_pesan_plain, "plain", "utf-8")
part2 = MIMEText(isi_pesan_html, "html", "utf-8")
msg.attach(part1)
msg.attach(part2)

try:
    # 1. Koneksi ke server SMTP menggunakan SSL untuk mengirim email
    print("📤 Mengirim email...")
    with smtplib.SMTP_SSL(smtp_server, smtp_port) as server:
        server.login(username, password)
        server.send_message(msg)
        print("✅ Email berhasil dikirim!")
    
    # 2. Simpan email ke folder Sent via IMAP
    print("\n💾 Menyimpan ke folder Sent...")
    with imaplib.IMAP4_SSL(imap_server, imap_port) as imap:
        imap.login(username, password)
        
        # List semua folder yang tersedia
        print("\n📁 Daftar folder yang tersedia:")
        status, folders = imap.list()
        
        folder_sent = None
        available_folders = []
        
        if status == 'OK':
            for folder in folders:
                folder_str = folder.decode() if isinstance(folder, bytes) else str(folder)
                print(f"   {folder_str}")
                available_folders.append(folder_str)
                
                # Extract nama folder dari response IMAP
                # Format biasanya: (\\HasNoChildren) "." "FolderName"
                parts = folder_str.split('"')
                if len(parts) >= 3:
                    folder_name = parts[-2]
                    
                    # Cek apakah ini folder Sent (case-insensitive)
                    folder_lower = folder_name.lower()
                    if 'sent' in folder_lower or 'terkirim' in folder_lower:
                        folder_sent = folder_name
                        print(f"\n✓ Folder Sent ditemukan: '{folder_name}'")
                        break
        
        # Jika tidak ditemukan, coba beberapa opsi default
        if not folder_sent:
            print("\n⚠️  Folder Sent tidak ditemukan otomatis. Mencoba opsi default...")
            default_options = ["Sent", "INBOX.Sent", "Sent Items", "Sent Messages", "Terkirim"]
            
            for option in default_options:
                try:
                    # Coba select folder untuk memastikan ada
                    status, data = imap.select(option, readonly=True)
                    if status == 'OK':
                        folder_sent = option
                        print(f"✓ Menggunakan folder: '{option}'")
                        break
                except:
                    continue
        
        # Jika masih belum ketemu, gunakan default "Sent"
        if not folder_sent:
            folder_sent = "Sent"
            print(f"⚠️  Menggunakan default: '{folder_sent}'")
        
        # Simpan email ke folder Sent
        print(f"\n📥 Menyimpan email ke folder '{folder_sent}'...")
        try:
            result = imap.append(
                folder_sent,
                '\\Seen',  # Flag sebagai sudah dibaca
                None,  # Tidak set waktu khusus
                msg.as_bytes()  # Email dalam format bytes
            )
            
            if result[0] == 'OK':
                print(f"✅ Email tersimpan di folder '{folder_sent}' Roundcube!")
            else:
                print(f"⚠️  Response: {result}")
                
        except imaplib.IMAP4.error as append_error:
            print(f"❌ Error saat menyimpan ke '{folder_sent}': {append_error}")
            print("💡 Tip: Coba buat folder 'Sent' di Roundcube terlebih dahulu.")
        
except smtplib.SMTPException as e:
    print("❌ Gagal mengirim email (SMTP Error):", e)
except imaplib.IMAP4.error as e:
    print("❌ Gagal menyimpan ke folder Sent (IMAP Error):", e)
except Exception as e:
    print("❌ Terjadi kesalahan:", e)
