/* animasi.js - berjalan di browser: skeleton, hitung naik, riak tombol, spinner. */
(function () {
  var html = document.documentElement;
  var kurangGerak = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // ---- Skeleton: class "memuat" dihapus setelah halaman siap ----
  function selesaiMemuat() { html.classList.remove("memuat"); }
  window.addEventListener("load", function () { setTimeout(selesaiMemuat, kurangGerak ? 0 : 550); });

  // Tombol Kembali di browser: bersihkan skeleton dan spinner yang tersisa.
  window.addEventListener("pageshow", function (e) {
    if (e.persisted) {
      selesaiMemuat();
      document.querySelectorAll(".proses").forEach(function (b) { b.classList.remove("proses"); });
    }
  });

  document.addEventListener("DOMContentLoaded", function () {
    // ---- Baris tabel muncul bergantian (nomor urut dipakai CSS sebagai jeda) ----
    document.querySelectorAll("tbody tr").forEach(function (tr, i) {
      tr.style.setProperty("--i", Math.min(i, 15));
    });

    // ---- Angka dashboard menghitung naik dari 0 ----
    document.querySelectorAll(".angka").forEach(function (el) {
      var target = parseInt(el.textContent, 10);
      if (isNaN(target) || target === 0 || kurangGerak) return;
      var mulai = null, durasi = 900;
      el.textContent = "0";
      function langkah(t) {
        if (mulai === null) mulai = t;
        var p = Math.min((t - mulai) / durasi, 1);          // kemajuan 0..1
        el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3)));   // melambat di akhir
        if (p < 1) requestAnimationFrame(langkah);
      }
      setTimeout(function () { requestAnimationFrame(langkah); }, 600);   // tunggu skeleton hilang
    });
  });

  // ---- Efek riak di titik klik pada tombol ----
  document.addEventListener("click", function (e) {
    var tombol = e.target.closest(".tombol");
    if (!tombol || kurangGerak) return;
    var kotak = tombol.getBoundingClientRect();
    var ukuran = Math.max(kotak.width, kotak.height);
    var r = document.createElement("span");
    r.className = "riak";
    r.style.width = r.style.height = ukuran + "px";
    r.style.left = (e.clientX - kotak.left - ukuran / 2) + "px";
    r.style.top = (e.clientY - kotak.top - ukuran / 2) + "px";
    tombol.appendChild(r);
    setTimeout(function () { r.remove(); }, 650);
  });

  // ---- Spinner di tombol saat form dikirim ----
  document.addEventListener("submit", function (e) {
    setTimeout(function () {
      if (e.defaultPrevented) return;                       // batal di konfirmasi "Hapus?"
      var b = e.target.querySelector("button.tombol");
      if (b) b.classList.add("proses");
    }, 0);
  });

  // ---- Skeleton muncul lagi saat pindah halaman lewat link internal ----
  document.addEventListener("click", function (e) {
    var a = e.target.closest("a[href]");
    if (!a || e.defaultPrevented || e.ctrlKey || e.metaKey || e.shiftKey || e.button !== 0) return;
    if (a.target === "_blank" || a.origin !== location.origin || a.hasAttribute("download")) return;
    if (a.pathname === location.pathname && a.search === location.search) return;
    if (!kurangGerak) html.classList.add("memuat");
  });
})();
