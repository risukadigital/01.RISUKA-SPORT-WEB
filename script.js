// =====================================
// RISUKA SPORT - JAVASCRIPT
// =====================================
// =====================================
// 0. PENGUNCIAN PEMESANAN AWAL
// =====================================

const formPesanan = document.querySelector("#Pesanan-Produk form");

function kunciPemesanan() {
  if (!formPesanan) return;

  formPesanan
    .querySelectorAll("input, textarea, button")
    .forEach(function (item) {
      item.disabled = true;
    });
}

function bukaPemesanan() {
  if (!formPesanan) return;

  formPesanan
    .querySelectorAll("input, textarea, button")
    .forEach(function (item) {
      item.disabled = false;
    });
}

// Setiap halaman dibuka, pemesanan terkunci dahulu.
kunciPemesanan();
// =====================================
// 1. VERIFIKASI RESELLER
// =====================================

const formVerifikasi = document.querySelector("#formVerifikasiReseller");

if (formVerifikasi) {
  formVerifikasi.addEventListener("submit", async function (event) {
    event.preventDefault();

    const nama = document
      .getElementById("nama_reseller_verifikasi")
      .value.trim();
    const kode = document.getElementById("kode_unik").value.trim();

    if (!nama || !kode) {
      alert("Nama reseller dan kode unik wajib diisi.");
      return;
    }

    try {
      const response = await fetch("/api/verifikasi-reseller", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ nama, kode }),
      });

      const hasil = await response.json();

      if (!response.ok) {
        kunciPemesanan();
        alert(hasil.pesan || "Verifikasi gagal.");
        return;
      }

      if (hasil.status === "APPROVED") {
        bukaPemesanan();
      }

      alert(hasil.pesan);
    } catch (error) {
      alert("Gagal terhubung ke server. Silakan coba kembali.");
    }
  });
}

// =====================================
// 2. PEMESANAN PRODUK
// =====================================

if (formPesanan) {
  formPesanan.addEventListener("submit", async function (event) {
    event.preventDefault();

    const kategori = document.querySelectorAll(
      '#Pesanan-Produk input[name="kategori[]"]',
    );

    const kategoriDipilih = [];
    kategori.forEach(function (item) {
      if (item.checked) {
        kategoriDipilih.push(item.value);
      }
    });

    const detail = document.getElementById("pesanan_prodak").value.trim();

    if (kategoriDipilih.length === 0 || detail === "") {
      alert("Silakan pilih kategori dan isi detail pesanan.");
      return;
    }

    try {
      const response = await fetch("/api/pesanan", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          kategori: kategoriDipilih,
          detail: detail,
        }),
      });

      const hasil = await response.json();

      if (!response.ok) {
        kunciPemesanan();
        alert(hasil.pesan || "Verifikasi gagal.");
        return;
      }

      if (hasil.status === "APPROVED") {
        bukaPemesanan();
      }

      alert(hasil.pesan);
      if (!response.ok) {
        alert(hasil.pesan || "Pesanan gagal dikirim.");
        return;
      }

      alert(hasil.pesan);
      formPesanan.reset();
    } catch (error) {
      alert("Gagal terhubung ke server. Silakan coba kembali.");
    }
  });
}

// =====================================
// 3. PENDAFTARAN RESELLER
// =====================================

const formReseller = document.querySelector("#Reseller form");

if (formReseller) {
  formReseller.addEventListener("submit", async function (event) {
    event.preventDefault();

    const nama = document.getElementById("nama_reseller").value.trim();
    const alamat = document.getElementById("alamat").value.trim();
    const nomorHP = document.getElementById("nomor_Hp_Wa").value.trim();
    const email = document.getElementById("email").value.trim();

    const kodeUnik = document
      .getElementById("kode_unik_pendaftaran")
      .value.trim();

    if (!nama || !alamat || !nomorHP || !email || !kodeUnik) {
      alert("Semua kolom wajib diisi.");
      return;
    }

    const tombolRegister = formReseller.querySelector(
      'button[type="submit"], input[type="submit"]',
    );

    // Mencegah pengiriman berulang.
    if (tombolRegister && tombolRegister.disabled) {
      return;
    }

    if (tombolRegister) {
      tombolRegister.disabled = true;
      tombolRegister.textContent = "Sending...";
    }

    try {
      const response = await fetch("/api/reseller", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          nama,
          alamat,
          nomorHP,
          email,
          kodeUnik,
        }),
      });

      const hasil = await response.json();

      if (!response.ok) {
        alert(hasil.pesan || "Registration failed.");
        return;
      }

      // Kosongkan seluruh formulir setelah berhasil.
      formReseller.reset();

      // Pemberitahuan keberhasilan.
      alert(
        "REGISTRATION SUCCESSFUL!\n\n" +
          "Your reseller registration has been submitted successfully.\n\n" +
          "Please wait for approval from the RISUKA SPORT administrator.",
      );
    } catch (error) {
      alert(
        "Unable to connect to the server.\n" +
          "Your registration could not be confirmed. Please try again.",
      );
    } finally {
      // Aktifkan kembali tombol.
      if (tombolRegister) {
        tombolRegister.disabled = false;
        tombolRegister.textContent = "Register Reseller";
      }
    }
  });
}

// =====================================
// 4. LIGHT MODE
// =====================================

const tombolTema = document.getElementById("tombolTema");

if (tombolTema) {
  tombolTema.addEventListener("click", function () {
    document.body.classList.toggle("tema-terang");
  });
}
