DROP DATABASE IF EXISTS academia;
CREATE DATABASE academia;
USE academia;


CREATE TABLE PLANO (
    id_plano INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    preco DECIMAL(10, 2) NOT NULL,
    duracao INT NOT NULL,
    exclusividade VARCHAR(50)
);

INSERT INTO PLANO (nome, preco, duracao, exclusividade) VALUES
('Plano Mensal', 99.90, 30, 'Musculação'),
('Plano Trimestral', 269.70, 90, 'Musculação e Aeróbico'),
('Plano Anual', 958.80, 365, 'Acesso Total + Avaliação');

SELECT * FROM PLANO;

CREATE TABLE PROFESSORES (
    id_professor INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    telefone VARCHAR(20),
    especialidade VARCHAR(100),
    cpf VARCHAR(14) UNIQUE NOT NULL,
    email VARCHAR(100),
    endereco VARCHAR(255),
    salario DECIMAL(10, 2)
);

CREATE TABLE EXERCICIOS (
    id_exercicios INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    agrupamento_muscular VARCHAR(100)
);


CREATE TABLE ALUNO (
    id_aluno INT AUTO_INCREMENT PRIMARY KEY,
    id_plano INT NOT NULL,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    endereco VARCHAR(255),
    idade INT,
    cpf VARCHAR(14) UNIQUE NOT NULL,
    telefone VARCHAR(20),
    CONSTRAINT fk_aluno_plano FOREIGN KEY (id_plano) REFERENCES PLANO(id_plano)
);

CREATE TABLE TREINOS (
    id_treinos INT AUTO_INCREMENT PRIMARY KEY,
    id_professor INT NOT NULL,
    nome VARCHAR(100) NOT NULL,
    objetivo VARCHAR(255),
    data_de_criacao DATE,
    tipo VARCHAR(50),
    CONSTRAINT fk_treinos_professor FOREIGN KEY (id_professor) REFERENCES PROFESSORES(id_professor)
);


CREATE TABLE MENSALIDADES (
    id_pagamento INT AUTO_INCREMENT PRIMARY KEY,
    id_aluno INT NOT NULL,
    valor DECIMAL(10, 2) NOT NULL,
    data DATE NOT NULL,
    status VARCHAR(50) NOT NULL,
    CONSTRAINT fk_mensalidades_aluno FOREIGN KEY (id_aluno) references ALUNO(id_aluno)
);

CREATE TABLE ORIENTACAO (
    id_orientacao INT AUTO_INCREMENT PRIMARY KEY,
    id_aluno INT NOT NULL,
    id_professor INT NOT NULL,
    CONSTRAINT fk_orientacao_aluno FOREIGN KEY (id_aluno) REFERENCES ALUNO(id_aluno),
    CONSTRAINT fk_orientacao_professor FOREIGN KEY (id_professor) REFERENCES PROFESSORES(id_professor)
);

CREATE TABLE PRESCRICAO (
    id_prescricao INT AUTO_INCREMENT PRIMARY KEY,
    id_alunos INT NOT NULL,
    id_treinos INT NOT NULL,
    CONSTRAINT fk_prescricao_aluno FOREIGN KEY (id_alunos) REFERENCES ALUNO(id_aluno),
    CONSTRAINT fk_prescricao_treinos FOREIGN KEY (id_treinos) REFERENCES TREINOS(id_treinos)
);

CREATE TABLE ITEM_TREINO (
    id_item_treino INT AUTO_INCREMENT PRIMARY KEY,
    id_treinos INT NOT NULL,
    id_exercicios INT NOT NULL,
    CONSTRAINT fk_item_treino_treinos FOREIGN KEY (id_treinos) REFERENCES TREINOS(id_treinos),
    CONSTRAINT fk_item_treino_exercicios FOREIGN KEY (id_exercicios) REFERENCES EXERCICIOS(id_exercicios)
);