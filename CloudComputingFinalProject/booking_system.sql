-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Aug 14, 2026 at 09:14 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `booking_system`
--

-- --------------------------------------------------------

--
-- Table structure for table `bookings`
--

CREATE TABLE `bookings` (
  `booking_id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `car_id` int(11) NOT NULL,
  `total_price` decimal(10,2) NOT NULL,
  `status` varchar(30) NOT NULL DEFAULT 'Received',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `appointment_date` date NOT NULL,
  `status_updated_at` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `bookings`
--

INSERT INTO `bookings` (`booking_id`, `user_id`, `car_id`, `total_price`, `status`, `created_at`, `appointment_date`, `status_updated_at`) VALUES
(1, 6, 1, 750.00, 'Cancelled', '2026-08-13 17:33:55', '2026-08-16', '2026-08-14 04:04:14'),
(2, 6, 1, 700.00, 'Completed', '2026-08-13 17:35:40', '2026-08-15', '2026-08-14 03:20:52'),
(3, 6, 1, 3670.00, 'Received', '2026-08-13 19:48:38', '2026-08-14', NULL),
(4, 6, 1, 2150.00, 'Received', '2026-08-13 20:11:12', '2026-08-29', NULL);

-- --------------------------------------------------------

--
-- Table structure for table `booking_items`
--

CREATE TABLE `booking_items` (
  `booking_item_id` int(11) NOT NULL,
  `booking_id` int(11) NOT NULL,
  `product_id` int(11) NOT NULL,
  `price` decimal(10,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `booking_items`
--

INSERT INTO `booking_items` (`booking_item_id`, `booking_id`, `product_id`, `price`) VALUES
(1, 1, 3, 750.00),
(2, 2, 19, 700.00),
(3, 3, 3, 750.00),
(4, 3, 17, 300.00),
(5, 3, 20, 1500.00),
(6, 3, 9, 600.00),
(7, 3, 22, 500.00),
(8, 3, 23, 20.00),
(9, 4, 2, 350.00),
(10, 4, 17, 300.00),
(11, 4, 20, 1500.00);

-- --------------------------------------------------------

--
-- Table structure for table `cars`
--

CREATE TABLE `cars` (
  `car_id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `car_name` varchar(100) NOT NULL,
  `number_plate` varchar(20) NOT NULL,
  `color` varchar(50) NOT NULL,
  `brand_id` int(11) NOT NULL,
  `type_id` int(11) NOT NULL,
  `displacement_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `cars`
--

INSERT INTO `cars` (`car_id`, `user_id`, `car_name`, `number_plate`, `color`, `brand_id`, `type_id`, `displacement_id`) VALUES
(1, 6, 'GT86', 'ANG 3283', 'White', 3, 5, 4);

-- --------------------------------------------------------

--
-- Table structure for table `car_brands`
--

CREATE TABLE `car_brands` (
  `brand_id` int(11) NOT NULL,
  `brand_name` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `car_brands`
--

INSERT INTO `car_brands` (`brand_id`, `brand_name`) VALUES
(4, 'BMW'),
(11, 'Ford'),
(10, 'Honda'),
(13, 'Lamborghini'),
(12, 'Lexus'),
(5, 'Mercedes'),
(8, 'Nissan'),
(7, 'Perodua'),
(9, 'Porsche'),
(6, 'Proton'),
(3, 'Toyota');

-- --------------------------------------------------------

--
-- Table structure for table `car_types`
--

CREATE TABLE `car_types` (
  `type_id` int(11) NOT NULL,
  `type_name` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `car_types`
--

INSERT INTO `car_types` (`type_id`, `type_name`) VALUES
(5, 'Coupe'),
(4, 'EV'),
(3, 'Hybrid'),
(2, 'Sedan'),
(1, 'SUV');

-- --------------------------------------------------------

--
-- Table structure for table `engine_displacements`
--

CREATE TABLE `engine_displacements` (
  `displacement_id` int(11) NOT NULL,
  `displacement_cc` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `engine_displacements`
--

INSERT INTO `engine_displacements` (`displacement_id`, `displacement_cc`) VALUES
(1, '1.0L'),
(2, '1.5L'),
(3, '1.8L'),
(4, '2.0L'),
(5, '2.4L'),
(6, '3.0L'),
(7, '3.5L'),
(8, '4.0L');

-- --------------------------------------------------------

--
-- Table structure for table `notifications`
--

CREATE TABLE `notifications` (
  `notification_id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `booking_id` int(11) NOT NULL,
  `message` varchar(255) NOT NULL,
  `is_read` tinyint(4) NOT NULL DEFAULT 0,
  `created_at` datetime NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `notifications`
--

INSERT INTO `notifications` (`notification_id`, `user_id`, `booking_id`, `message`, `is_read`, `created_at`) VALUES
(1, 6, 3, 'Your appointment has been received.', 1, '2026-08-14 03:48:38'),
(2, 6, 4, 'Your appointment has been received.', 1, '2026-08-14 04:11:12');

-- --------------------------------------------------------

--
-- Table structure for table `services`
--

CREATE TABLE `services` (
  `service_id` int(11) NOT NULL,
  `service_name` varchar(100) NOT NULL,
  `description` varchar(255) NOT NULL,
  `is_active` tinyint(1) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `services`
--

INSERT INTO `services` (`service_id`, `service_name`, `description`, `is_active`) VALUES
(1, 'ECU DIAGNOSTICS', 'Computer diagnostics and fault code checking.', 1),
(2, 'TYRE CHANGE', 'Professional tyre removal and replacement.', 1),
(3, 'WHEEL ALIGNMENT', 'Correct wheel angles for better handling and tyre wear.', 1),
(4, 'WHEEL BALANCING', 'Wheel balancing for smoother and more stable driving.', 1),
(5, 'VEHICLE SERVICE', 'Routine maintenance including engine oil and filter servicing.', 1),
(6, 'BATTERY CHANGE', 'Battery inspection, removal and replacement.', 1);

-- --------------------------------------------------------

--
-- Table structure for table `service_product`
--

CREATE TABLE `service_product` (
  `product_id` int(11) NOT NULL,
  `service_id` int(11) NOT NULL,
  `product_name` varchar(100) NOT NULL,
  `description` varchar(255) DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL,
  `price` decimal(10,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `service_product`
--

INSERT INTO `service_product` (`product_id`, `service_id`, `product_name`, `description`, `is_active`, `price`) VALUES
(1, 6, 'Lead Acid Battery', 'Economical Battery', 1, 150.00),
(2, 6, 'AGM Battery', 'Normal Battery', 1, 350.00),
(3, 6, 'Lithium-ion Battery', 'Premium Battery', 1, 750.00),
(7, 5, 'Basic Package', 'Engine Oil Change , Oil Filter , Air Filter , Aircond Filter', 1, 200.00),
(8, 5, 'Advanced Package ', 'Engine Oil , Oil Filter , Transmission Oil , Coolant , Air Filter , Aircond Filter', 1, 400.00),
(9, 5, 'Full Package ', 'Engine Oil , Oil Filter , Transmission Oil , Axle Oil , Brake Oil , Coolant , Air Filter , Aircond Filter', 1, 600.00),
(17, 1, 'Clear Fault Code', 'ECU inspection and engine error code removal', 1, 300.00),
(18, 2, 'Max Value Package', 'Economy Tyre (4pcs)', 1, 250.00),
(19, 2, 'Sport Package', 'Performance Tyre (4pcs)', 1, 700.00),
(20, 2, 'Sport + Package', 'Ultra High Performance Tyre (4pcs)', 1, 1500.00),
(21, 3, 'Basic Package', '4 wheel alignment', 1, 85.00),
(22, 3, 'Track Package', 'Racing chassis setup', 1, 500.00),
(23, 4, 'Wheel Balancing', '', 1, 20.00);

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `user_id` int(11) NOT NULL,
  `name` varchar(100) NOT NULL,
  `email` varchar(150) NOT NULL,
  `password` varchar(255) NOT NULL,
  `role` varchar(20) NOT NULL DEFAULT 'user',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`user_id`, `name`, `email`, `password`, `role`, `created_at`) VALUES
(3, 'JohnDoe2', 'johndoe2@gmail.com', 'scrypt:32768:8:1$RW6L1fldH6M5FltD$be3985f3bb7edb9457fedd775d3526c85743d04959f453a21ac09820b8d6401edb3d291558b142b0c54231ebf7fe36f7844ae7397a40400556b75925fd0f9d8f', 'user', '2026-08-12 08:43:06'),
(4, 'johndoe', 'johndoe@gmail.com', 'scrypt:32768:8:1$ymDP8hVEw5Q5DyaC$148fa9c62f68bc36db75c0bdabcd949d8ef0e49860afe4f258d83a974a0e80b90a1641f83d2af2c7d203f24ca6a0139abb30da356880ccc61527de44e26819b3', 'user', '2026-08-12 08:44:06'),
(5, 'johndoe3', 'johndoe3@gmail.com', 'scrypt:32768:8:1$rxChsGB0rkYEdyKi$6c657da8c179d72d8ad28c298038077cdd690ff4b8058ee45a9c0e5db58eb71e1818c551ad55ca47d8dd60a0b89d001dd7c9b9ba5f5af3f88d8784043deae0f4', 'user', '2026-08-13 13:38:11'),
(6, 'Hermen', 'test@gmail.com', 'scrypt:32768:8:1$FkCblOKYoZCAVQnZ$e557bc47290937cc24d19b8c4c341d2c2a293399c66eab6aebd5caeafeb82e796a88281817e2f67dfe139c367ded6730cfbaf137e7a2c0c8235589e23b070f60', 'user', '2026-08-13 13:42:16'),
(8, 'admin', 'admin@gmail.com', 'scrypt:32768:8:1$0uh3N89ckoCTsXvi$dd096445822cafeab287429dc84dfa8f70fefd19241522921104259c21b13bb354d9da6c584cc8b395d7468ce1449704247825eac2575794a7f5615387f97364', 'admin', '2026-08-13 17:57:47');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `bookings`
--
ALTER TABLE `bookings`
  ADD PRIMARY KEY (`booking_id`),
  ADD UNIQUE KEY `appointment_date` (`appointment_date`),
  ADD KEY `user_id` (`user_id`),
  ADD KEY `car_id` (`car_id`);

--
-- Indexes for table `booking_items`
--
ALTER TABLE `booking_items`
  ADD PRIMARY KEY (`booking_item_id`),
  ADD KEY `product_id` (`product_id`),
  ADD KEY `booking_id` (`booking_id`);

--
-- Indexes for table `cars`
--
ALTER TABLE `cars`
  ADD PRIMARY KEY (`car_id`),
  ADD KEY `user_id` (`user_id`),
  ADD KEY `brand_id` (`brand_id`),
  ADD KEY `type_id` (`type_id`),
  ADD KEY `displacement_id` (`displacement_id`);

--
-- Indexes for table `car_brands`
--
ALTER TABLE `car_brands`
  ADD PRIMARY KEY (`brand_id`),
  ADD UNIQUE KEY `brand_name` (`brand_name`);

--
-- Indexes for table `car_types`
--
ALTER TABLE `car_types`
  ADD PRIMARY KEY (`type_id`),
  ADD UNIQUE KEY `type_name` (`type_name`);

--
-- Indexes for table `engine_displacements`
--
ALTER TABLE `engine_displacements`
  ADD PRIMARY KEY (`displacement_id`),
  ADD UNIQUE KEY `displacement_cc` (`displacement_cc`);

--
-- Indexes for table `notifications`
--
ALTER TABLE `notifications`
  ADD PRIMARY KEY (`notification_id`),
  ADD KEY `user_id` (`user_id`),
  ADD KEY `booking_id` (`booking_id`);

--
-- Indexes for table `services`
--
ALTER TABLE `services`
  ADD PRIMARY KEY (`service_id`);

--
-- Indexes for table `service_product`
--
ALTER TABLE `service_product`
  ADD PRIMARY KEY (`product_id`),
  ADD KEY `service_id` (`service_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`user_id`),
  ADD UNIQUE KEY `email` (`email`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `bookings`
--
ALTER TABLE `bookings`
  MODIFY `booking_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `booking_items`
--
ALTER TABLE `booking_items`
  MODIFY `booking_item_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=12;

--
-- AUTO_INCREMENT for table `cars`
--
ALTER TABLE `cars`
  MODIFY `car_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `car_brands`
--
ALTER TABLE `car_brands`
  MODIFY `brand_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=14;

--
-- AUTO_INCREMENT for table `car_types`
--
ALTER TABLE `car_types`
  MODIFY `type_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `engine_displacements`
--
ALTER TABLE `engine_displacements`
  MODIFY `displacement_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT for table `notifications`
--
ALTER TABLE `notifications`
  MODIFY `notification_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `services`
--
ALTER TABLE `services`
  MODIFY `service_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `service_product`
--
ALTER TABLE `service_product`
  MODIFY `product_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=24;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `user_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `bookings`
--
ALTER TABLE `bookings`
  ADD CONSTRAINT `bookings_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`),
  ADD CONSTRAINT `bookings_ibfk_2` FOREIGN KEY (`car_id`) REFERENCES `cars` (`car_id`);

--
-- Constraints for table `booking_items`
--
ALTER TABLE `booking_items`
  ADD CONSTRAINT `booking_items_ibfk_1` FOREIGN KEY (`product_id`) REFERENCES `service_product` (`product_id`),
  ADD CONSTRAINT `booking_items_ibfk_2` FOREIGN KEY (`booking_id`) REFERENCES `bookings` (`booking_id`) ON DELETE CASCADE;

--
-- Constraints for table `cars`
--
ALTER TABLE `cars`
  ADD CONSTRAINT `cars_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `cars_ibfk_2` FOREIGN KEY (`brand_id`) REFERENCES `car_brands` (`brand_id`) ON UPDATE CASCADE,
  ADD CONSTRAINT `cars_ibfk_3` FOREIGN KEY (`type_id`) REFERENCES `car_types` (`type_id`) ON UPDATE CASCADE,
  ADD CONSTRAINT `cars_ibfk_4` FOREIGN KEY (`displacement_id`) REFERENCES `engine_displacements` (`displacement_id`) ON UPDATE CASCADE;

--
-- Constraints for table `notifications`
--
ALTER TABLE `notifications`
  ADD CONSTRAINT `notifications_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE,
  ADD CONSTRAINT `notifications_ibfk_2` FOREIGN KEY (`booking_id`) REFERENCES `bookings` (`booking_id`) ON DELETE CASCADE;

--
-- Constraints for table `service_product`
--
ALTER TABLE `service_product`
  ADD CONSTRAINT `service_product_ibfk_1` FOREIGN KEY (`service_id`) REFERENCES `services` (`service_id`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
