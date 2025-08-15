import random
import string

def gera_senha(tamanho=8):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
    return senha

if __name__ == "__main__":
    try:
        tamanho = int(input("digite o tamanho da senha: ") or 8)
        print("Senha gerada:", gera_senha(tamanho))
    except ValueError:
        print("digite um número válido")
