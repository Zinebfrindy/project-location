import mysql.connector

CFG = dict(host="localhost", user="root", password="123456", database="gestion_stages")

def connect():
    return mysql.connector.connect(**CFG)

def run(sql, vals=()):
    conn = connect()
    c = conn.cursor()
    c.execute(sql, vals)
    rows = c.fetchall()
    conn.commit()
    conn.close()
    return rows

def setup():
    conn = mysql.connector.connect(host="localhost", user="root", password="123456")
    c = conn.cursor()
    c.execute("CREATE DATABASE IF NOT EXISTS gestion_stages")
    c.execute("USE gestion_stages")
    c.execute("CREATE TABLE IF NOT EXISTS encadrant (id_encadrant INT AUTO_INCREMENT PRIMARY KEY, nom VARCHAR(100), prenom VARCHAR(100), specialite VARCHAR(100), email VARCHAR(100))")
    c.execute("CREATE TABLE IF NOT EXISTS entreprise (id_entreprise INT AUTO_INCREMENT PRIMARY KEY, nom VARCHAR(100), adresse VARCHAR(200), telephone VARCHAR(20), email VARCHAR(100))")
    c.execute("CREATE TABLE IF NOT EXISTS etudiant (id_etudiant INT AUTO_INCREMENT PRIMARY KEY, nom VARCHAR(100), prenom VARCHAR(100), email VARCHAR(100), telephone VARCHAR(20), id_encadrant INT, FOREIGN KEY (id_encadrant) REFERENCES encadrant(id_encadrant))")
    c.execute("CREATE TABLE IF NOT EXISTS stage (id_stage INT AUTO_INCREMENT PRIMARY KEY, titre VARCHAR(200), description TEXT, date_debut DATE, date_fin DATE, id_etudiant INT, id_entreprise INT, FOREIGN KEY (id_etudiant) REFERENCES etudiant(id_etudiant), FOREIGN KEY (id_entreprise) REFERENCES entreprise(id_entreprise))")
    conn.commit()
    conn.close()
