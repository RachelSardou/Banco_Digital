import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="localhost",      # ajuste conforme seu ambiente
        user="pythinho",           # seu usuário MySQL
        password="12345678",  # sua senha MySQL
        database="banco_digital"
    )

def listar_contas():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM contas")
    contas = cursor.fetchall()
    conn.close()
    return contas

def buscar_conta(numero):
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM contas WHERE numero = %s", (numero,))
    conta = cursor.fetchone()
    conn.close()
    return conta

def criar_conta(nome, agencia, numero, saldo, tipo, limite=None, aniversario=None):
    conn = conectar()
    cursor = conn.cursor()
    sql = """
    INSERT INTO contas (nome, agencia, numero, saldo, tipo, limite, aniversario)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    cursor.execute(sql, (nome, agencia, numero, saldo, tipo, limite, aniversario))
    conn.commit()
    conn.close()

def atualizar_saldo(numero, novo_saldo):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("UPDATE contas SET saldo = %s WHERE numero = %s", (novo_saldo, numero))
    conn.commit()
    conn.close()
