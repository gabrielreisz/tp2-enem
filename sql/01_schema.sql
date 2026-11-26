DROP DATABASE IF EXISTS tp2_enem;
CREATE DATABASE tp2_enem CHARACTER SET utf8mb4;
USE tp2_enem;

CREATE TABLE Municipio (
    CodIbge INT NOT NULL,
    Nome    VARCHAR(100) NOT NULL,
    Uf      CHAR(2) NOT NULL,
    PRIMARY KEY (CodIbge)
);

CREATE TABLE Prova (
    CodProva INT NOT NULL,
    Area     CHAR(2) NOT NULL,
    Cor      VARCHAR(20) NOT NULL,
    PRIMARY KEY (CodProva)
);

CREATE TABLE Item (
    CodItem    INT NOT NULL,
    Habilidade TINYINT,
    Gabarito   CHAR(1),
    ParamA     DECIMAL(9,5),
    ParamB     DECIMAL(9,5),
    ParamC     DECIMAL(9,5),
    Anulado    TINYINT NOT NULL,
    PRIMARY KEY (CodItem)
);

CREATE TABLE Contem (
    CodProva INT NOT NULL,
    CodItem  INT NOT NULL,
    Posicao  SMALLINT NOT NULL,
    PRIMARY KEY (CodProva, CodItem),
    KEY fk_contem_item (CodItem),
    FOREIGN KEY (CodProva) REFERENCES Prova (CodProva) ON DELETE CASCADE,
    FOREIGN KEY (CodItem) REFERENCES Item (CodItem) ON DELETE RESTRICT
);

CREATE TABLE Participante (
    Inscricao         BIGINT NOT NULL,
    FaixaEtaria       TINYINT,
    Sexo              CHAR(1),
    EstadoCivil       TINYINT,
    CorRaca           TINYINT,
    Conclusao         TINYINT,
    TipoEscola        TINYINT,
    Renda             CHAR(1),
    EscolPai          CHAR(1),
    EscolMae          CHAR(1),
    Moradores         TINYINT,
    SitRedacao        TINYINT,
    NotaRedacao       SMALLINT,
    MunProva          INT NOT NULL,
    MunEscola         INT,
    DepAdmEscola      TINYINT,
    LocalizacaoEscola TINYINT,
    PRIMARY KEY (Inscricao),
    KEY fk_part_munprova (MunProva),
    KEY fk_part_munescola (MunEscola),
    FOREIGN KEY (MunProva) REFERENCES Municipio (CodIbge) ON DELETE RESTRICT,
    FOREIGN KEY (MunEscola) REFERENCES Municipio (CodIbge) ON DELETE SET NULL
);

CREATE TABLE Realiza (
    Inscricao BIGINT NOT NULL,
    CodProva  INT NOT NULL,
    Nota      DECIMAL(5,1) NOT NULL,
    PRIMARY KEY (Inscricao, CodProva),
    KEY fk_realiza_prova (CodProva),
    FOREIGN KEY (Inscricao) REFERENCES Participante (Inscricao) ON DELETE CASCADE,
    FOREIGN KEY (CodProva) REFERENCES Prova (CodProva) ON DELETE RESTRICT
);

CREATE TABLE Bens (
    Inscricao  BIGINT NOT NULL,
    Bem        VARCHAR(20) NOT NULL,
    Quantidade TINYINT NOT NULL,
    PRIMARY KEY (Inscricao, Bem),
    FOREIGN KEY (Inscricao) REFERENCES Participante (Inscricao) ON DELETE CASCADE
);
