CREATE DATABASE discord;
USE discord;

CREATE TABLE Users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(50) UNIQUE NOT NULL,
  email VARCHAR(100) UNIQUE NOT NULL,
  password VARCHAR(100) NOT NULL
);

CREATE TABLE Roles (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE UserRoles (
  user_id INT NOT NULL,
  role_id INT NOT NULL,
  PRIMARY KEY (user_id, role_id),
  FOREIGN KEY (user_id) REFERENCES Users(id),
  FOREIGN KEY (role_id) REFERENCES Roles(id)
);

CREATE TABLE Games (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE GameRooms (
  id INT AUTO_INCREMENT PRIMARY KEY,
  game_id INT NOT NULL,
  room_name VARCHAR(100),
  FOREIGN KEY (game_id) REFERENCES Games(id)
);

CREATE TABLE UserGameRooms (
  user_id INT NOT NULL,
  gameRoom_id INT NOT NULL,
  PRIMARY KEY (user_id, gameRoom_id),
  FOREIGN KEY (user_id) REFERENCES Users(id),
  FOREIGN KEY (gameRoom_id) REFERENCES GameRooms(id)
);

CREATE TABLE Chats (
  id INT AUTO_INCREMENT PRIMARY KEY,
  gameRoom_id INT NOT NULL,
  game_id INT NOT NULL,
  FOREIGN KEY (gameRoom_id) REFERENCES GameRooms(id),
  FOREIGN KEY (game_id) REFERENCES Games(id)
);

CREATE TABLE Messages (
  id INT AUTO_INCREMENT PRIMARY KEY,
  chat_id INT NOT NULL,
  user_id INT NOT NULL,
  text TEXT NOT NULL,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (chat_id) REFERENCES Chats(id),
  FOREIGN KEY (user_id) REFERENCES Users(id)
);

CREATE TABLE Photos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  message_id INT NOT NULL,
  url VARCHAR(255) NOT NULL,
  FOREIGN KEY (message_id) REFERENCES Messages(id)
);

CREATE TABLE Audios (
  id INT AUTO_INCREMENT PRIMARY KEY,
  message_id INT NOT NULL,
  url VARCHAR(255) NOT NULL,
  FOREIGN KEY (message_id) REFERENCES Messages(id)
);

CREATE TABLE PrivateMessages (
  id INT AUTO_INCREMENT PRIMARY KEY,
  sender_id INT NOT NULL,
  receiver_id INT NOT NULL,
  content TEXT NOT NULL,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (sender_id) REFERENCES Users(id),
  FOREIGN KEY (receiver_id) REFERENCES Users(id)
);

CREATE INDEX idx_message_user ON Messages(user_id);
CREATE INDEX idx_chat_game ON Chats(game_id);
CREATE INDEX idx_photo_message ON Photos(message_id);

INSERT INTO Users (username, email, password) VALUES
('nazar', 'nazar@example.com', 'pass123'),
('admin', 'admin@example.com', 'adminpass'),
('gamer1', 'gamer1@example.com', 'g123'),
('gamer2', 'gamer2@example.com', 'g456'),
('mod', 'mod@example.com', 'modpass'),
('tester', 'tester@example.com', 'testpass');

INSERT INTO Roles (name) VALUES
('Admin'), ('Moderator'), ('Player'), ('Guest'), ('Bot'), ('Tester');

INSERT INTO UserRoles (user_id, role_id) VALUES
(1, 1), (2, 2), (3, 3), (4, 3), (5, 5), (6, 6);

INSERT INTO Games (name) VALUES
('Minecraft'), ('Valorant'), ('CS:GO'), ('Among Us'), ('Fortnite'), ('Rocket League'), ('League of Legends');

INSERT INTO GameRooms (game_id, room_name) VALUES
(1, 'Room A'), (2, 'Room B'), (3, 'Room C'), (4, 'Room D'), (5, 'Room E'), (6, 'Room F'), (7, 'LoL Room');

INSERT INTO UserGameRooms (user_id, gameRoom_id) VALUES
(1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (1, 7), (2, 7);

INSERT INTO Chats (gameRoom_id, game_id) VALUES
(1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7);

INSERT INTO Messages (chat_id, user_id, text, created_at) VALUES
(1, 1, 'Привіт усім!', '2025-08-20'),
(1, 1, 'Готовий до рейду!', '2025-09-02'),
(2, 2, 'Граємо сьогодні?', '2025-09-05'),
(2, 2, 'Починаємо raid о 21:00', '2025-09-10'),
(3, 3, 'Хто в команді?', '2025-09-03'),
(3, 3, 'raid буде складним', '2025-09-15'),
(4, 4, 'Зустрічаємось о 20:00', '2025-09-01'),
(4, 4, 'Я вже в лобі', '2025-09-02'),
(5, 5, 'Хто ще буде?', '2025-09-03'),
(5, 5, 'raid почався!', '2025-09-04'),
(6, 6, 'Збираємось на гру!', '2025-09-05'),
(6, 6, 'raid завершено успішно', '2025-09-06'),
(7, 1, 'LoL — хто в лінію?', '2025-09-07'),
(7, 2, 'Я беру ADC!', '2025-09-08');

INSERT INTO Photos (message_id, url) VALUES
(1, 'photo1.jpg'), (2, 'photo2.jpg'), (3, 'photo3.jpg'),
(4, 'photo4.jpg'), (5, 'photo5.jpg'), (6, 'photo6.jpg'),
(7, 'photo7.jpg'), (8, 'photo8.jpg'), (9, 'photo9.jpg'),
(10, 'photo10.jpg'), (11, 'photo11.jpg'), (12, 'photo12.jpg');

INSERT INTO Audios (message_id, url) VALUES
(1, 'audio1.mp3'), (2, 'audio2.mp3'), (3, 'audio3.mp3'),
(4, 'audio4.mp3'), (5, 'audio5.mp3'), (6, 'audio6.mp3'),
(7, 'audio7.mp3'), (8, 'audio8.mp3'), (9, 'audio9.mp3'),
(10, 'audio10.mp3'), (11, 'audio11.mp3'), (12, 'audio12.mp3');

INSERT INTO PrivateMessages (sender_id, receiver_id, content, created_at) VALUES
(1, 2, 'Привіт, як справи?', '2025-09-01'),
(2, 3, 'Можеш допомогти з налаштуванням?', '2025-09-02'),
(3, 4, 'Зустрінемось в грі?', '2025-09-03'),
(4, 5, 'Я вже готовий', '2025-09-04'),
(5, 6, 'Дякую за гру!', '2025-09-05'),
(6, 1, 'До зустрічі!', '2025-09-06'),
(1, 3, 'Ти сьогодні граєш?', '2025-09-07'),
(2, 4, 'Зайди в чат!', '2025-09-08');