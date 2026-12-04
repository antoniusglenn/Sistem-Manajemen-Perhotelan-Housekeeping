-- phpMyAdmin SQL Dump
-- version 5.2.3
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Generation Time: Nov 30, 2026 at 01:46 PM
-- Server version: 8.4.3
-- PHP Version: 8.3.36

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `database_perhotelan`
--

-- --------------------------------------------------------

--
-- Table structure for table `akses_petugas`
--

CREATE TABLE `akses_petugas` (
  `id_akses` int NOT NULL,
  `id_petugas` int NOT NULL,
  `username` varchar(100) NOT NULL,
  `password` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `akses_petugas`
--

INSERT INTO `akses_petugas` (`id_akses`, `id_petugas`, `username`, `password`, `email`) VALUES
(701, 101, 'glenn2828', '#glenn2008', 'Antonius@gmail.com');

-- --------------------------------------------------------

--
-- Table structure for table `iventaris_kamar`
--

CREATE TABLE `iventaris_kamar` (
  `id_iventaris` int NOT NULL,
  `id_kamar` int NOT NULL,
  `nama_barang` varchar(100) NOT NULL,
  `jumlah` int NOT NULL,
  `kondisi` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `iventaris_kamar`
--

INSERT INTO `iventaris_kamar` (`id_iventaris`, `id_kamar`, `nama_barang`, `jumlah`, `kondisi`) VALUES
(601, 901, 'tv', 1, 'baik');

-- --------------------------------------------------------

--
-- Table structure for table `jadwal_pembersihan`
--

CREATE TABLE `jadwal_pembersihan` (
  `id_jadwal` int NOT NULL,
  `id_petugas` int NOT NULL,
  `id_kamar` int NOT NULL,
  `tanggal` date NOT NULL,
  `status_pembersihan` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `jadwal_pembersihan`
--

INSERT INTO `jadwal_pembersihan` (`id_jadwal`, `id_petugas`, `id_kamar`, `tanggal`, `status_pembersihan`) VALUES
(301, 101, 901, '2026-11-24', 'bersih');

-- --------------------------------------------------------

--
-- Table structure for table `kamar`
--

CREATE TABLE `kamar` (
  `id_kamar` int NOT NULL,
  `id_status` int NOT NULL,
  `no_kamar` varchar(50) NOT NULL,
  `tipe_kamar` varchar(50) NOT NULL,
  `harga` decimal(10,0) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `kamar`
--

INSERT INTO `kamar` (`id_kamar`, `id_status`, `no_kamar`, `tipe_kamar`, `harga`) VALUES
(901, 1, '6101', 'standard', 180000);

-- --------------------------------------------------------

--
-- Table structure for table `laporan_kerusakan`
--

CREATE TABLE `laporan_kerusakan` (
  `id_laporan` int NOT NULL,
  `id_petugas` int NOT NULL,
  `id_kamar` int NOT NULL,
  `id_iventaris` int NOT NULL,
  `tanggal_lapor` date NOT NULL,
  `jenis_kerusakan` varchar(100) NOT NULL,
  `status_perbaikan` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `laporan_kerusakan`
--

INSERT INTO `laporan_kerusakan` (`id_laporan`, `id_petugas`, `id_kamar`, `id_iventaris`, `tanggal_lapor`, `jenis_kerusakan`, `status_perbaikan`) VALUES
(201, 101, 901, 601, '2026-11-26', 'tidak bisa nyala', 'sudah diperbaiki');

-- --------------------------------------------------------

--
-- Table structure for table `permintaan_tamu`
--

CREATE TABLE `permintaan_tamu` (
  `id_permintaan` int NOT NULL,
  `id_tamu` int NOT NULL,
  `id_kamar` int NOT NULL,
  `id_petugas` int NOT NULL,
  `tanggal_permintaan` datetime NOT NULL,
  `jenis_permintaan` varchar(100) NOT NULL,
  `status_permintaan` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `permintaan_tamu`
--

INSERT INTO `permintaan_tamu` (`id_permintaan`, `id_tamu`, `id_kamar`, `id_petugas`, `tanggal_permintaan`, `jenis_permintaan`, `status_permintaan`) VALUES
(501, 401, 901, 101, '2026-11-24 06:24:57', 'meminta gula dan teh celup  ', 'selesai');

-- --------------------------------------------------------

--
-- Table structure for table `petugas_housekeeping`
--

CREATE TABLE `petugas_housekeeping` (
  `id_petugas` int NOT NULL,
  `nama_petugas` varchar(100) NOT NULL,
  `no_hp` varchar(50) NOT NULL,
  `shift` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `petugas_housekeeping`
--

INSERT INTO `petugas_housekeeping` (`id_petugas`, `nama_petugas`, `no_hp`, `shift`) VALUES
(101, 'Antonius', '087832559071', 'pagi');

-- --------------------------------------------------------

--
-- Table structure for table `reservasi`
--

CREATE TABLE `reservasi` (
  `id_reservasi` int NOT NULL,
  `id_tamu` int NOT NULL,
  `id_kamar` int NOT NULL,
  `tanggal_check_in` datetime NOT NULL,
  `tanggal_check_out` datetime NOT NULL,
  `status_reservasi` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `reservasi`
--

INSERT INTO `reservasi` (`id_reservasi`, `id_tamu`, `id_kamar`, `tanggal_check_in`, `tanggal_check_out`, `status_reservasi`) VALUES
(401, 401, 901, '2026-11-24 06:27:22', '2026-11-25 12:30:00', 'sudah booking');

-- --------------------------------------------------------

--
-- Table structure for table `status_kamar`
--

CREATE TABLE `status_kamar` (
  `id_status` int NOT NULL,
  `keterangan` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `status_kamar`
--

INSERT INTO `status_kamar` (`id_status`, `keterangan`) VALUES
(1, 'tersedia'),
(2, 'terisi');

-- --------------------------------------------------------

--
-- Table structure for table `tamu`
--

CREATE TABLE `tamu` (
  `id_tamu` int NOT NULL,
  `no_identitas` varchar(50) NOT NULL,
  `nama_tamu` varchar(100) NOT NULL,
  `no_hp` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `tamu`
--

INSERT INTO `tamu` (`id_tamu`, `no_identitas`, `nama_tamu`, `no_hp`) VALUES
(401, '900231', 'ishak', '087754981242');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `akses_petugas`
--
ALTER TABLE `akses_petugas`
  ADD PRIMARY KEY (`id_akses`),
  ADD KEY `id_petugas` (`id_petugas`);

--
-- Indexes for table `iventaris_kamar`
--
ALTER TABLE `iventaris_kamar`
  ADD PRIMARY KEY (`id_iventaris`),
  ADD KEY `id_kamar` (`id_kamar`);

--
-- Indexes for table `jadwal_pembersihan`
--
ALTER TABLE `jadwal_pembersihan`
  ADD PRIMARY KEY (`id_jadwal`),
  ADD KEY `id_kamar` (`id_kamar`),
  ADD KEY `id_petugas` (`id_petugas`);

--
-- Indexes for table `kamar`
--
ALTER TABLE `kamar`
  ADD PRIMARY KEY (`id_kamar`),
  ADD KEY `id_status` (`id_status`);

--
-- Indexes for table `laporan_kerusakan`
--
ALTER TABLE `laporan_kerusakan`
  ADD PRIMARY KEY (`id_laporan`),
  ADD KEY `id_iventaris` (`id_iventaris`),
  ADD KEY `id_kamar` (`id_kamar`),
  ADD KEY `id_petugas` (`id_petugas`);

--
-- Indexes for table `permintaan_tamu`
--
ALTER TABLE `permintaan_tamu`
  ADD PRIMARY KEY (`id_permintaan`),
  ADD KEY `id_kamar` (`id_kamar`),
  ADD KEY `id_petugas` (`id_petugas`),
  ADD KEY `id_tamu` (`id_tamu`);

--
-- Indexes for table `petugas_housekeeping`
--
ALTER TABLE `petugas_housekeeping`
  ADD PRIMARY KEY (`id_petugas`);

--
-- Indexes for table `reservasi`
--
ALTER TABLE `reservasi`
  ADD PRIMARY KEY (`id_reservasi`),
  ADD KEY `id_kamar` (`id_kamar`),
  ADD KEY `id_tamu` (`id_tamu`);

--
-- Indexes for table `status_kamar`
--
ALTER TABLE `status_kamar`
  ADD PRIMARY KEY (`id_status`);

--
-- Indexes for table `tamu`
--
ALTER TABLE `tamu`
  ADD PRIMARY KEY (`id_tamu`);

--
-- Constraints for dumped tables
--

--
-- Constraints for table `akses_petugas`
--
ALTER TABLE `akses_petugas`
  ADD CONSTRAINT `akses_petugas_ibfk_1` FOREIGN KEY (`id_petugas`) REFERENCES `petugas_housekeeping` (`id_petugas`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `iventaris_kamar`
--
ALTER TABLE `iventaris_kamar`
  ADD CONSTRAINT `iventaris_kamar_ibfk_1` FOREIGN KEY (`id_kamar`) REFERENCES `kamar` (`id_kamar`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `jadwal_pembersihan`
--
ALTER TABLE `jadwal_pembersihan`
  ADD CONSTRAINT `jadwal_pembersihan_ibfk_1` FOREIGN KEY (`id_kamar`) REFERENCES `kamar` (`id_kamar`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `jadwal_pembersihan_ibfk_2` FOREIGN KEY (`id_petugas`) REFERENCES `petugas_housekeeping` (`id_petugas`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `kamar`
--
ALTER TABLE `kamar`
  ADD CONSTRAINT `kamar_ibfk_1` FOREIGN KEY (`id_status`) REFERENCES `status_kamar` (`id_status`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `laporan_kerusakan`
--
ALTER TABLE `laporan_kerusakan`
  ADD CONSTRAINT `laporan_kerusakan_ibfk_1` FOREIGN KEY (`id_iventaris`) REFERENCES `iventaris_kamar` (`id_iventaris`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `laporan_kerusakan_ibfk_2` FOREIGN KEY (`id_kamar`) REFERENCES `kamar` (`id_kamar`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `laporan_kerusakan_ibfk_3` FOREIGN KEY (`id_petugas`) REFERENCES `petugas_housekeeping` (`id_petugas`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `permintaan_tamu`
--
ALTER TABLE `permintaan_tamu`
  ADD CONSTRAINT `permintaan_tamu_ibfk_1` FOREIGN KEY (`id_kamar`) REFERENCES `kamar` (`id_kamar`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `permintaan_tamu_ibfk_2` FOREIGN KEY (`id_petugas`) REFERENCES `petugas_housekeeping` (`id_petugas`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `permintaan_tamu_ibfk_3` FOREIGN KEY (`id_tamu`) REFERENCES `tamu` (`id_tamu`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `reservasi`
--
ALTER TABLE `reservasi`
  ADD CONSTRAINT `reservasi_ibfk_1` FOREIGN KEY (`id_kamar`) REFERENCES `kamar` (`id_kamar`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `reservasi_ibfk_2` FOREIGN KEY (`id_tamu`) REFERENCES `tamu` (`id_tamu`) ON DELETE CASCADE ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
