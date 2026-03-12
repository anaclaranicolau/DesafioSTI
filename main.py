import csv

class Aluno:
    def __init__(self, nome, matricula, telefone, email, uffmail, status):
        self.nome = nome
        self.matricula = matricula
        self.telefone = telefone
        self.email = email
        self.uffmail = uffmail
        self.status = status


def ler_alunos():
    alunos = []

    with open("alunos.csv", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)

        for linha in leitor:
            aluno = Aluno(
                linha["nome"],
                linha["matricula"],
                linha["telefone"],
                linha["email"],
                linha["uffmail"],
                linha["status"]
            )

            alunos.append(aluno)

    return alunos


def gerar_emails(nome):
    partes = nome.lower().split()

    primeiro = partes[0]
    ultimo = partes[-1]

    opcoes = [
        f"{primeiro}_{ultimo}@id.uff.br",
        f"{primeiro}{ultimo}@id.uff.br",
        f"{primeiro[0]}{ultimo}@id.uff.br",
        f"{primeiro}{partes[1][0]}@id.uff.br"
    ]

    return opcoes


def main():

    alunos = ler_alunos()

    matricula = input("Digite sua matrícula: ")

    aluno_encontrado = None

    for aluno in alunos:
        if aluno.matricula == matricula:
            aluno_encontrado = aluno
            break

    if aluno_encontrado is None:
        print("Aluno não encontrado.")
        return

    if aluno_encontrado.status.lower() != "ativo":
        print("Apenas alunos ativos podem criar UFFMail.")
        return

    if aluno_encontrado.uffmail != "":
        print("Você já possui um UFFMail.")
        return

    opcoes = gerar_emails(aluno_encontrado.nome)

    primeiro_nome = aluno_encontrado.nome.split()[0]

    print(f"\n{primeiro_nome}, escolha uma das opções abaixo para o seu UFFMail:\n")

    for i, email in enumerate(opcoes):
        print(f"{i+1} - {email}")

    escolha = int(input())

    email_escolhido = opcoes[escolha - 1]

    print(f"\nA criação de seu e-mail ({email_escolhido}) será feita nos próximos minutos.")
    print(f"Um SMS foi enviado para {aluno_encontrado.telefone} com a sua senha de acesso.")


main()