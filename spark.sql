-- phpMyAdmin SQL Dump
-- version 5.0.3
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3308:3307
-- Generation Time: Oct 15, 2025 at 06:10 PM
-- Server version: 10.4.14-MariaDB
-- PHP Version: 7.4.27

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `spark`
--

-- --------------------------------------------------------

--
-- Table structure for table `cart_items`
--

CREATE TABLE `cart_items` (
  `id` int(11) NOT NULL,
  `user_id` int(11) DEFAULT NULL,
  `session_id` varchar(255) DEFAULT NULL,
  `product_id` int(11) NOT NULL,
  `quantity` int(11) NOT NULL,
  `created_at` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `chat_logs`
--

CREATE TABLE `chat_logs` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `query` text NOT NULL,
  `bot_response` text DEFAULT NULL,
  `created_at` datetime NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `orders`
--

CREATE TABLE `orders` (
  `id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `product_name` varchar(100) NOT NULL,
  `quantity` int(11) NOT NULL,
  `total_price` float NOT NULL,
  `purchase_date` datetime NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `orders`
--

INSERT INTO `orders` (`id`, `username`, `product_name`, `quantity`, `total_price`, `purchase_date`) VALUES
(1, 'harjani2', 'Wireless Headphones', 1, 6499, '2025-10-05 10:32:05'),
(2, 'Guest', 'Smart Watch', 1, 15999, '2025-10-05 10:32:15'),
(3, 'sid', 'Phone Case', 1, 1999, '2025-10-05 10:32:26'),
(4, 'joker', 'Smart Watch', 1, 15999, '2025-10-05 10:34:03'),
(5, 'joker', 'Laptop Backpack', 1, 3999, '2025-10-05 10:34:03'),
(6, 'joker', 'Wireless Mouse', 1, 2799, '2025-10-05 10:34:03');

-- --------------------------------------------------------

--
-- Table structure for table `order_items`
--

CREATE TABLE `order_items` (
  `id` int(11) NOT NULL,
  `order_id` int(11) NOT NULL,
  `product_id` int(11) NOT NULL,
  `quantity` int(11) NOT NULL,
  `price` float NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `products`
--

CREATE TABLE `products` (
  `id` int(11) NOT NULL,
  `name` varchar(100) NOT NULL,
  `description` text DEFAULT NULL,
  `price` float NOT NULL,
  `image` varchar(255) DEFAULT NULL,
  `category` varchar(50) DEFAULT NULL,
  `created_at` datetime NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `products`
--

INSERT INTO `products` (`id`, `name`, `description`, `price`, `image`, `category`, `created_at`) VALUES
(1, 'Wireless Headphones', 'High-quality wireless headphones with noise cancellation', 6499, 'https://placehold.co/400x400/8B5CF6/FFF?text=Wireless+Headphones&font=roboto', 'Electronics', '2025-10-04 15:09:23'),
(2, 'Smart Watch', 'Feature-rich smartwatch with fitness tracking', 15999, 'https://placehold.co/400x400/3B82F6/FFF?text=Smart+Watch&font=roboto', 'Electronics', '2025-10-04 15:09:23'),
(3, 'Laptop Backpack', 'Durable laptop backpack with multiple compartments', 3999, 'https://placehold.co/400x400/10B981/FFF?text=Laptop+Backpack&font=roboto', 'Accessories', '2025-10-04 15:09:23'),
(4, 'USB-C Cable', 'Fast charging USB-C cable, 6ft length', 1599, 'https://placehold.co/400x400/F59E0B/FFF?text=USB-C+Cable&font=roboto', 'Accessories', '2025-10-04 15:09:23'),
(5, 'Bluetooth Speaker', 'Portable Bluetooth speaker with 12-hour battery life', 4799, 'https://placehold.co/400x400/EF4444/FFF?text=Bluetooth+Speaker&font=roboto', 'Electronics', '2025-10-04 15:09:23'),
(6, 'Phone Case', 'Shockproof phone case with elegant design', 1999, 'https://placehold.co/400x400/EC4899/FFF?text=Phone+Case&font=roboto', 'Accessories', '2025-10-04 15:09:23'),
(7, 'Wireless Mouse', 'Ergonomic wireless mouse with precision tracking', 2799, 'https://placehold.co/400x400/6366F1/FFF?text=Wireless+Mouse&font=roboto', 'Accessories', '2025-10-04 15:09:23'),
(8, 'Mechanical Keyboard', 'RGB mechanical keyboard with customizable keys', 10499, 'https://placehold.co/400x400/8B5CF6/FFF?text=Mechanical+Keyboard&font=roboto', 'Electronics', '2025-10-04 15:09:23'),
(9, 'Wireless Earbuds', 'True wireless earbuds with charging case', 8999, 'https://placehold.co/400x400/14B8A6/FFF?text=Wireless+Earbuds&font=roboto', 'Electronics', '2025-10-04 15:09:23'),
(10, 'Power Bank 20000mAh', 'High-capacity power bank for all devices', 2499, 'https://placehold.co/400x400/F97316/FFF?text=Power+Bank&font=roboto', 'Electronics', '2025-10-04 15:09:23'),
(11, 'Gaming Mouse Pad', 'Large RGB gaming mouse pad with smooth surface', 899, 'https://placehold.co/400x400/06B6D4/FFF?text=Gaming+Mouse+Pad&font=roboto', 'Accessories', '2025-10-04 15:09:23'),
(12, 'Webcam HD 1080p', 'Full HD webcam with auto-focus and microphone', 5499, 'https://placehold.co/400x400/84CC16/FFF?text=Webcam+HD&font=roboto', 'Electronics', '2025-10-04 15:09:23'),
(13, 'Phone Stand', 'Adjustable phone stand for desk or bedside', 599, 'https://placehold.co/400x400/EAB308/FFF?text=Phone+Stand&font=roboto', 'Accessories', '2025-10-04 15:09:23'),
(14, 'Laptop Cooling Pad', 'Laptop cooling pad with dual fans', 1899, 'https://placehold.co/400x400/A855F7/FFF?text=Cooling+Pad&font=roboto', 'Accessories', '2025-10-04 15:09:23'),
(15, 'USB Hub 7-Port', '7-port USB 3.0 hub with power adapter', 1299, 'https://placehold.co/400x400/F43F5E/FFF?text=USB+Hub&font=roboto', 'Electronics', '2025-10-04 15:09:23'),
(16, 'Screen Cleaner Kit', 'Professional screen cleaning kit for all devices', 499, 'https://placehold.co/400x400/22D3EE/FFF?text=Screen+Cleaner&font=roboto', 'Accessories', '2025-10-04 15:09:23'),
(17, 'Cable Organizer Set', 'Cable management organizer set of 10 pieces', 699, 'https://placehold.co/400x400/34D399/FFF?text=Cable+Organizer&font=roboto', 'Accessories', '2025-10-04 15:09:23'),
(18, 'Portable SSD 1TB', 'Ultra-fast portable SSD with USB-C connection', 9999, 'https://placehold.co/400x400/FB923C/FFF?text=Portable+SSD&font=roboto', 'Electronics', '2025-10-04 15:09:23'),
(19, 'Smart LED Bulb', 'WiFi smart LED bulb with color changing', 1299, 'https://placehold.co/400x400/A78BFA/FFF?text=Smart+LED+Bulb&font=roboto', 'Electronics', '2025-10-04 15:09:23'),
(20, 'Desk Lamp LED', 'Adjustable LED desk lamp with touch control', 2299, 'https://placehold.co/400x400/4ADE80/FFF?text=Desk+Lamp&font=roboto', 'Accessories', '2025-10-04 15:09:23');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `username` varchar(100) NOT NULL,
  `password` varchar(255) NOT NULL,
  `is_admin` tinyint(1) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `username`, `password`, `is_admin`) VALUES
(1, 'harjani', 'scrypt:32768:8:1$i8n6nbMTs5mzuTdf$dc502c33b69a1473ca3914137df79a179b534a3fa6b75e63f45db955be23fad2bbc1f0ccbdccf0ee8360d2c56f84ef634dd095300beb65fccec312679ca36dd9', 0),
(2, 'admin', 'scrypt:32768:8:1$zpOiqItrEV9EGagi$a71ec85b61a8e851584ce94507521cc97de5d5998e6f57cf92f68857c30ff5bff4d0f0274d63eb10623e5a8e27d78b356be57e421f852e7722c2abdc769a26af', 1),
(3, 'sid', 'scrypt:32768:8:1$nVLVO731vryAW8GJ$84eed7aa949fd6e87700aabedde90851ab75875da02c115d2d6249b308af91aad5dee2b9dfc72f191de4a2ab246493c0a24b835dc2b79f6887e6e33ff301ffee', 0);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `cart_items`
--
ALTER TABLE `cart_items`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`),
  ADD KEY `product_id` (`product_id`);

--
-- Indexes for table `chat_logs`
--
ALTER TABLE `chat_logs`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`);

--
-- Indexes for table `orders`
--
ALTER TABLE `orders`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `order_items`
--
ALTER TABLE `order_items`
  ADD PRIMARY KEY (`id`),
  ADD KEY `order_id` (`order_id`),
  ADD KEY `product_id` (`product_id`);

--
-- Indexes for table `products`
--
ALTER TABLE `products`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `cart_items`
--
ALTER TABLE `cart_items`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `chat_logs`
--
ALTER TABLE `chat_logs`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `orders`
--
ALTER TABLE `orders`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `order_items`
--
ALTER TABLE `order_items`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `products`
--
ALTER TABLE `products`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=21;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `cart_items`
--
ALTER TABLE `cart_items`
  ADD CONSTRAINT `cart_items_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `cart_items_ibfk_2` FOREIGN KEY (`product_id`) REFERENCES `products` (`id`);

--
-- Constraints for table `chat_logs`
--
ALTER TABLE `chat_logs`
  ADD CONSTRAINT `chat_logs_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`);

--
-- Constraints for table `order_items`
--
ALTER TABLE `order_items`
  ADD CONSTRAINT `order_items_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `orders` (`id`),
  ADD CONSTRAINT `order_items_ibfk_2` FOREIGN KEY (`product_id`) REFERENCES `products` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
