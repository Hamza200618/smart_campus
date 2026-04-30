-- phpMyAdmin SQL Dump
-- version 5.2.0
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Apr 30, 2026 at 08:58 PM
-- Server version: 10.4.24-MariaDB
-- PHP Version: 8.1.6

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `aict_man`
--

-- --------------------------------------------------------

--
-- Table structure for table `admins`
--

CREATE TABLE `admins` (
  `id` int(11) NOT NULL,
  `admin_name` varchar(100) NOT NULL,
  `admin_email` varchar(100) NOT NULL,
  `admin_password` varchar(255) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `admins`
--

INSERT INTO `admins` (`id`, `admin_name`, `admin_email`, `admin_password`, `created_at`) VALUES
(1, 'Hamza', 'hamza@gmail.com', '@hamza123', '2026-01-20 10:47:00'),
(2, 'Ameer', 'ameer@gmail.com', '@ameer123', '2026-01-20 10:47:00'),
(3, 'Huzaifa', 'huzaifa@gmail.com', '@huzaifa123', '2026-01-20 10:47:00');

-- --------------------------------------------------------

--
-- Table structure for table `complaints`
--

CREATE TABLE `complaints` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `category` varchar(100) NOT NULL,
  `description` text NOT NULL,
  `status` varchar(50) DEFAULT 'Pending',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `complaints`
--

INSERT INTO `complaints` (`id`, `user_id`, `category`, `description`, `status`, `created_at`) VALUES
(1, 1, 'Library', 'No New Stock of Books', 'Pending', '2026-01-18 19:06:38'),
(2, 2, 'Cafeteria', 'Banches are too old', 'Pending', '2026-01-18 19:09:14'),
(3, 3, 'Hostel', 'Hostel Rooms are not Available for Students', 'Pending', '2026-01-20 12:05:27'),
(4, 1, 'Library', 'books are too old', 'Pending', '2026-01-21 05:21:21'),
(5, 1, 'Security', 'Guards are not alaert on the back gate of university', 'Pending', '2026-01-27 19:32:16'),
(6, 1, 'Library', 'no okkkhhhkuiawvf', 'Pending', '2026-01-28 08:42:46'),
(7, 5, 'Cafeteria', 'Too Hot, No ventilation, Fans Problem', 'Pending', '2026-04-19 11:03:07');

-- --------------------------------------------------------

--
-- Table structure for table `resources`
--

CREATE TABLE `resources` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `resource_name` varchar(255) NOT NULL,
  `reason` text NOT NULL,
  `status` varchar(50) DEFAULT 'Pending',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `resources`
--

INSERT INTO `resources` (`id`, `user_id`, `resource_name`, `reason`, `status`, `created_at`) VALUES
(1, 1, 'Projector', 'Listening lectures without projector makes difficulty', 'Pending', '2026-01-18 19:07:30'),
(2, 2, 'Projector', 'It is difficult to listen lectures without projector', 'Pending', '2026-01-18 19:10:55'),
(3, 1, 'Watercooler', 'not available', 'Pending', '2026-01-21 05:21:55'),
(4, 1, 'Lighting', 'hjfyyqyfgr qu', 'Pending', '2026-01-28 08:43:34'),
(5, 5, 'Projector', 'No projector in class', 'Pending', '2026-04-19 11:04:00');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `name` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password` varchar(255) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `name`, `email`, `password`, `created_at`) VALUES
(1, 'Syed hamza Kamal', 'syedhamzakamal77@gmail.com', '@hamza123', '2026-01-18 19:06:10'),
(2, 'Ameer Uddin', 'ameer@gmail.com', 'ameer123', '2026-01-18 19:08:21'),
(3, 'Huzaifa', 'huzaifaabdullah@gmail.com', '@huzaifa11', '2026-01-20 12:04:03'),
(4, 'Sufiyan', 'sufiyan@gmail.com', 'sufiyan123', '2026-01-21 05:18:54'),
(5, 'Affan', 'affan@gmail.com', '@affan123', '2026-04-19 11:00:11');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `admins`
--
ALTER TABLE `admins`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `admin_email` (`admin_email`);

--
-- Indexes for table `complaints`
--
ALTER TABLE `complaints`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`);

--
-- Indexes for table `resources`
--
ALTER TABLE `resources`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `email` (`email`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `admins`
--
ALTER TABLE `admins`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `complaints`
--
ALTER TABLE `complaints`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `resources`
--
ALTER TABLE `resources`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `complaints`
--
ALTER TABLE `complaints`
  ADD CONSTRAINT `complaints_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`);

--
-- Constraints for table `resources`
--
ALTER TABLE `resources`
  ADD CONSTRAINT `resources_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
