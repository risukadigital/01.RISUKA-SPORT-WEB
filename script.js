const formVerifikasi = document.querySelector("#Verifikasi-Reseller form");

formVerifikasi.addEventListener("submit", async function (event) {
  event.preventDefault();

  const nama = document.getElementById("nama_reseller_verifikasi").value.trim();
  const kode = document.getElementById("kode_unik").value.trim();

  if (!nama || !kode) {
    alert("Nama reseller dan kode unik wajib diisi.");
    return;
  }

  const response = await fetch("/api/verifikasi-reseller", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ nama, kode }),
  });

  const hasil = await response.json();
  alert(hasil.pesan);
});

const formPesanan = document.querySelector("#Pesanan-Produk form");

formPesanan.addEventListener("submit", async function (event) {
  event.preventDefault();

  const kategori = document.querySelectorAll(
    '#Pesanan-Produk input[name="kategori[]"]',
  );

  const kategoriDipilih = [];

  kategori.forEach(function (item) {
    if (item.checked) kategoriDipilih.push(item.value);
  });

  const detail = document.getElementById("pesanan_prodak").value.trim();

  if (kategoriDipilih.length === 0 || detail === "") {
    alert("Silakan pilih kategori dan isi detail pesanan.");
    return;
  }

  const response = await fetch("/api/pesanan", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      kategori: kategoriDipilih,
      detail: detail,
    }),
  });

  const hasil = await response.json();
  alert(hasil.pesan);
});

const formReseller = document.querySelector("#Reseller form");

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
  alert(hasil.pesan);
});

const tombolTema = document.getElementById("tombolTema");

tombolTema.addEventListener("click", function () {
  document.body.classList.toggle("tema-terang");
});
