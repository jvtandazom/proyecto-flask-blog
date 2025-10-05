-- PROYECTO FLASK - SISTEMA DE BLOG
-- Base de datos: blog_flask

CREATE DATABASE IF NOT EXISTS blog_flask;
USE blog_flask;

-- TABLA USUARIOS
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- TABLA CATEGORÍAS
CREATE TABLE categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- TABLA POSTS (RELACIONADA CON USUARIOS Y CATEGORÍAS)
CREATE TABLE posts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    user_id INT NOT NULL,
    category_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    -- LLAVES FORÁNEAS PARA RELACIONES
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE CASCADE
);

-- DATOS DE PRUEBA
INSERT INTO users (username, email, password) VALUES 
('admin', 'admin@blog.com', 'scrypt:32768:8:1$J9h4r8V9q5YtD3zM$hashed_password'),
('maria', 'maria@email.com', 'scrypt:32768:8:1$J9h4r8V9q5YtD3zM$hashed_password');

INSERT INTO categories (name, description) VALUES 
('Tecnología', 'Posts sobre tecnología e innovación'),
('Deportes', 'Noticias y análisis deportivos'),
('Educación', 'Contenido educativo y tutoriales');

INSERT INTO posts (title, content, user_id, category_id) VALUES 
('Introducción a Flask', 'Flask es un framework web ligero para Python...', 1, 1),
('Mi primer post', 'Este es mi primer post en el blog...', 2, 3);