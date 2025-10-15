-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 15-10-2025 a las 19:32:10
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `crud_flask_python`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `carros`
--

CREATE TABLE `carros` (
  `id` int(11) NOT NULL,
  `marca` varchar(45) NOT NULL,
  `modelo` varchar(45) NOT NULL,
  `year` varchar(45) NOT NULL,
  `color` varchar(45) NOT NULL,
  `puertas` varchar(45) NOT NULL,
  `favorito` varchar(45) NOT NULL,
  `foto` varchar(45) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `carros`
--

INSERT INTO `carros` (`id`, `marca`, `modelo`, `year`, `color`, `puertas`, `favorito`, `foto`) VALUES
(1, 'BMW', 'BMW X7', '2022', 'Gris', '4', 'Si', 'R5Q2IZSTU6BVDWL3CA9H.png'),
(2, 'Ford', 'CAMIONETA', '2022', 'Blanco', '4', 'Si', 'ZHKTJE319UCDIB6F7A_5.png'),
(3, 'Chevrolet', 'Onix Turbo', '2013', 'Blanco', '2', 'No', 'IMWSBJD4O1UCA97N_R0P.jpg'),
(7, 'Toyota', 'Avalon', '2018', 'Gris', '2', 'No', '4IQKOW_31NFYL7BU9TPM.png'),
(8, 'Chevrolet', 'Joy HB', '2015', 'Rojo', '4', 'Si', 'Z1UR8IQMVSE3JWDLFNOT.jpg'),
(10, 'Mercedes-Benz', 'CLA Coupé', '2022', 'Blanco', '4', 'Si', 'SM_A2NQ13GZKOW0JIDP9.jpg'),
(11, 'Toyota', 'Supra MK4', '2010', 'Gris', '2', 'Si', 'FH0M14O9Y6C3QGLP82KI.jpg');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuarios`
--

CREATE TABLE `usuarios` (
  `id` int(11) NOT NULL,
  `nombre_completo` varchar(100) NOT NULL,
  `usuario` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL,
  `email` varchar(100) DEFAULT NULL,
  `fecha_registro` datetime DEFAULT current_timestamp(),
  `activo` tinyint(1) DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `usuarios`
--

INSERT INTO `usuarios` (`id`, `nombre_completo`, `usuario`, `password`, `email`, `fecha_registro`, `activo`) VALUES
(1, 'Juan Andres', 'user', 'scrypt:32768:8:1$968YRJXlRuCY9l0d$710a1080e3fcc15fae13f31ad4ed35aa064def359ade560ef54b89bcafa0859ade2a7363bcc15b189dfc06d82ee8500ec8df7e72f7f8c136682686dbdd99d69e', 'admin@inflatrack.com', '2025-10-15 11:57:24', 0),
(2, 'Alex Fer', 'alex', 'scrypt:32768:8:1$37rU3XBMuo3KSHvO$dc821fedab9f7fda7a2afa4b244a4b90217d6d0993a49b41812922f1115403aed1fab2f53cac341c085ad301c349c68c9c5818783a7ed2300b8271e51d344fec', 'alex1@gmail.com', '2025-10-15 12:15:59', 0),
(3, 'frank perez', 'frank', 'scrypt:32768:8:1$JAAGs7KFxqmcd4Dr$f1b84516c465ede474015a229d2a7e922a73da7179be261a1e5beca9292e01a09d47bf3ec6941aa23e243b80a06b3faecab82cb20ea405c727424053224db106', 'correo12@gmail.com', '2025-10-15 12:16:32', 0);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `carros`
--
ALTER TABLE `carros`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `usuario` (`usuario`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `carros`
--
ALTER TABLE `carros`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=12;

--
-- AUTO_INCREMENT de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
