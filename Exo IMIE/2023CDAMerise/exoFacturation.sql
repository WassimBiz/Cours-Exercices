#------------------------------------------------------------
#        Script MySQL.
#------------------------------------------------------------


#------------------------------------------------------------
# Table: Facture
#------------------------------------------------------------

CREATE TABLE Facture(
        idFacture   Int  Auto_increment  NOT NULL ,
        dateFacture Date NOT NULL
	,CONSTRAINT Facture_PK PRIMARY KEY (idFacture)
)ENGINE=InnoDB;


#------------------------------------------------------------
# Table: Article
#------------------------------------------------------------

CREATE TABLE Article(
        idArticle   Int  Auto_increment  NOT NULL ,
        nomArticle  Varchar (50) NOT NULL ,
        prixArticle Float NOT NULL
	,CONSTRAINT Article_PK PRIMARY KEY (idArticle)
)ENGINE=InnoDB;


#------------------------------------------------------------
# Table: Commander
#------------------------------------------------------------

CREATE TABLE Commande(
        idArticle       Int NOT NULL ,
        idFacture       Int NOT NULL ,
        quantiteArticle Int NOT NULL
	,CONSTRAINT Commander_PK PRIMARY KEY (idArticle,idFacture)

	,CONSTRAINT Commander_Article_FK FOREIGN KEY (idArticle) REFERENCES Article(idArticle)
	,CONSTRAINT Commander_Facture0_FK FOREIGN KEY (idFacture) REFERENCES Facture(idFacture)
)ENGINE=InnoDB;

