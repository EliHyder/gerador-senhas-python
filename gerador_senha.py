import re, random, string


caracteres = string.ascii_letters + string.digits + string.punctuation
def gerar_senha(tamanho=12):
    if tamanho < 4:
        raise ValueError("O tamanho da senha deve ser no mínimo 4 caracteres.")

    senha = "".join(random.choice(caracteres) for _ in range(tamanho))
    if (re.search(r"[a-z]", senha) and re.search(r"[A-Z]", senha) and
        re.search(r"\d", senha) and re.search(r"[!@#$%^&*(),.?\":{}|<>]", senha)):
        return senha
    else:
        return gerar_senha(tamanho)
    

senha = gerar_senha()
print(senha)
    