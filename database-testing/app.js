import mysql from "mysql2";

const connection = mysql.createConnection({
  host: "hizet.my.id", // IP server cPanel kamu
  user: "hizetmyi_sqtest1", // username database
  password: "hizetmyi_sqtest1", // password database
  database: "hizetmyi_sqtest1",
  port: 3306, // default port MySQL
});

connection.connect((err) => {
  if (err) {
    console.error("❌ Koneksi gagal:", err.message);
    return;
  }
  console.log("✅ Koneksi berhasil ke database");

  // Contoh ambil data dari table 'hafalan'
  connection.query("SELECT * FROM hafalan", (err, results) => {
    if (err) {
      console.error("❌ Gagal ambil data:", err.message);
    } else {
      console.log("📦 Data hafalan:", results);
    }

    // Tutup koneksi
    connection.end();
  });
});
