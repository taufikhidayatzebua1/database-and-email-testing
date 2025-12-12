# 🧪 Backend Testing Playground

A collection of testing scripts for database connectivity and email service validation. This toolkit helps developers quickly test and verify backend service integrations.

## 📋 Table of Contents

- [Features](#-features)
- [Project Structure](#-project-structure)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Usage](#-usage)
- [Configuration](#-configuration)
- [Technologies](#-technologies)
- [Contributing](#-contributing)
- [License](#-license)

## ✨ Features

- **Database Testing**: MySQL/MariaDB connection testing with mysql2
- **Email Testing**: Complete SMTP/IMAP email sending and storage validation
- **Multi-Language Support**: JavaScript (Node.js) and Python implementations
- **Production-Ready**: Professional email templates with HTML/Plain text fallback
- **IMAP Integration**: Automatic "Sent" folder synchronization

## 📁 Project Structure

```
backend-testing-playground/
├── database-testing/
│   └── app.js                    # MySQL connection test
├── email-testing/
│   ├── test-send-email.py        # Python email sender (complete)
│   ├── test-send-email.js        # JavaScript email sender (planned)
│   └── test-send-email.php       # PHP email sender (planned)
├── package.json                   # Node.js dependencies
└── README.md                      # This file
```

## 🔧 Prerequisites

### For Database Testing (Node.js)
- Node.js >= 14.0.0
- npm or yarn
- MySQL/MariaDB server access

### For Email Testing (Python)
- Python 3.7+
- SMTP/IMAP server access
- Valid email credentials

## 📦 Installation

### 1. Clone the repository
```bash
git clone <repository-url>
cd backend-testing-playground
```

### 2. Install Node.js dependencies
```bash
npm install
```

### 3. Install Python dependencies (for email testing)
```bash
pip install secure-smtplib  # Optional: for enhanced security
```

## 🚀 Usage

### Database Testing

Test MySQL database connection:

```bash
node database-testing/app.js
```

**Expected Output:**
```
✅ Koneksi berhasil ke database
📦 Data hafalan: [ ... ]
```

### Email Testing

Send test email with SMTP and save to Sent folder:

```bash
python email-testing/test-send-email.py
```

**Expected Output:**
```
📤 Mengirim email...
✅ Email berhasil dikirim!

💾 Menyimpan ke folder Sent...
📁 Daftar folder yang tersedia:
   ...
✓ Folder Sent ditemukan: 'Sent'
📥 Menyimpan email ke folder 'Sent'...
✅ Email tersimpan di folder 'Sent' Roundcube!
```

## ⚙️ Configuration

### Database Configuration

Edit `database-testing/app.js`:

```javascript
const connection = mysql.createConnection({
  host: "your-database-host",
  user: "your-database-user",
  password: "your-database-password",
  database: "your-database-name",
  port: 3306
});
```

### Email Configuration

Edit `email-testing/test-send-email.py`:

```python
# SMTP/IMAP Server Settings
username = "your-email@domain.com"
password = "your-password"
smtp_server = "mail.yourdomain.com"
smtp_port = 465
imap_server = "mail.yourdomain.com"
imap_port = 993

# Email Details
pengirim = username
penerima = "recipient@example.com"
subject = "Your Subject"
```

## 🛠️ Technologies

### Backend
- **Node.js** - JavaScript runtime
- **mysql2** - MySQL client for Node.js

### Email Services
- **Python 3** - Programming language
- **smtplib** - SMTP protocol client
- **imaplib** - IMAP4 protocol client
- **email.mime** - Email message construction

### Testing Tools
- Direct script execution
- Console logging for verification

## 🔒 Security Notes

⚠️ **Important**: This repository contains sample configurations with credentials.

**Before deploying:**
1. **Never commit real credentials** to version control
2. Use environment variables for sensitive data:
   ```bash
   export DB_HOST="your-host"
   export DB_USER="your-user"
   export DB_PASS="your-password"
   ```
3. Add `.env` files to `.gitignore`
4. Use credential management tools (e.g., dotenv, AWS Secrets Manager)

## 🐛 Troubleshooting

### Database Connection Issues
- Verify MySQL server is running
- Check firewall/port 3306 access
- Confirm user permissions: `GRANT ALL ON database.* TO 'user'@'host';`

### Email Sending Issues
- Verify SMTP/IMAP credentials
- Check server SSL/TLS support (port 465 for SSL, 587 for TLS)
- Ensure "Less Secure App Access" if using Gmail (or use App Passwords)
- Check spam/firewall settings

### IMAP Folder Issues
- Create "Sent" folder manually in webmail
- Check folder naming (some servers use "Sent Items" or "Sent Messages")
- Verify IMAP permissions for folder creation

## 📝 TODO

- [ ] Implement JavaScript email sender (`test-send-email.js`)
- [ ] Implement PHP email sender (`test-send-email.php`)
- [ ] Add environment variable support
- [ ] Create automated test suite
- [ ] Add database migration scripts
- [ ] Implement logging system
- [ ] Add API testing examples
- [ ] Docker containerization

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

**Your Name**
- Email: your-email@example.com
- GitHub: [@yourusername](https://github.com/yourusername)

## 🙏 Acknowledgments

- mysql2 library maintainers
- Python smtplib/imaplib contributors
- Open source community

---

**Note**: This is a testing toolkit. Always ensure you have proper authorization before testing against production servers.
