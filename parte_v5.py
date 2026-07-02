# ==========================================
# 1. MODELAGEM DAS CLASSES (POO)
# ==========================================

class Aluno:
    def __init__(self, nome, idade, notas):
        """Construtor da classe Aluno. Inicializa os atributos do objeto."""
        self.nome = nome
        self.idade = idade
        self.notas = notas

    def media(self):
        """Método que calcula e retorna a média das notas do próprio aluno."""
        return sum(self.notas) / len(self.notas)

    def situacao(self):
        """Método que avalia a média e retorna a string de classificação."""
        m = self.media()
        if m >= 7:
            return "Aprovado(a)"
        elif m >= 5:
            return "Recuperação"
        else:
            return "Reprovado(a)"

    def mostrar_boletim(self):
        """Método responsável por imprimir as informações individuais do aluno."""
        print(f"Aluno(a):  {self.nome} ({self.idade} anos)")
        print(f"Notas:     {self.notas}")
        print(f"Média:     {self.media():.1f}")
        print(f"Situação:  {self.situacao()}")
        print("-" * 30)


class Turma:
    def __init__(self):
        """Construtor da classe Turma. Inicializa a lista de objetos vazia."""
        self.alunos = []

    def adicionar(self, aluno):
        """Método que recebe um objeto da classe Aluno e o guarda na lista."""
        self.alunos.append(aluno)

    def resumo(self):
        """Método que processa a lista de objetos Aluno e exibe os dados da turma."""
        if not self.alunos:
            print("\n⚠ Nenhum aluno cadastrado ainda.")
            return

        # Contadores e acumuladores de objetos
        total_aprovados = 0
        total_recuperacao = 0
        total_reprovados = 0
        maior_aluno = None
        menor_aluno = None

        print("\n" + "═"*40)
        print("          BOLETINS INDIVIDUAIS          ")
        print("═"*40)

        for aluno in self.alunos:
            # O objeto aluno executa o seu próprio método de exibição
            aluno.mostrar_boletim()

            # Coleta de dados usando os métodos do objeto aluno
            sit = aluno.situacao()
            med = aluno.media()

            if sit == "Aprovado(a)":
                total_aprovados += 1
            elif sit == "Recuperação":
                total_recuperacao += 1
            else:
                total_reprovados += 1

            # Lógica de Maior / Menor comparando as médias dos objetos
            if maior_aluno is None or med > maior_aluno.media():
                maior_aluno = aluno
            if menor_aluno is None or med < menor_aluno.media():
                menor_aluno = aluno

        # Exibição do painel estatístico
        print("\n" + "═"*40)
        print("            RESUMO DA TURMA            ")
        print("═"*40)
        print(f"Total de alunos:  {len(self.alunos)}")
        print(f"Aprovados:        {total_aprovados}")
        print(f"Em recuperação:   {total_recuperacao}")
        print(f"Reprovados:       {total_reprovados}")

        if maior_aluno and menor_aluno:
            print(f"Maior média:      {maior_aluno.media():.1f} ({maior_aluno.nome})")
            print(f"Menor média:      {menor_aluno.media():.1f} ({menor_aluno.nome})")
        print("═"*40)


# ==========================================
# 2. FLUXO PRINCIPAL (MAIN)
# ==========================================

def main():
    # Instancia o objeto que vai gerenciar toda a nossa turma
    turma = Turma()

    while True:
        print("\n" + "="*30)
        print("      BOLETIM ESCOLAR (POO)      ")
        print("="*30)
        print("1. Cadastrar aluno")
        print("2. Listar todos os alunos")
        print("3. Sair")
        print("="*30)

        opcao = input("Opção: ")

        if opcao == "1":
            print("\n--- Novo Cadastro ---")
            nome = input("Nome do aluno(a): ")
            idade = int(input("Idade: "))
            
            notas = []
            for bimestre in range(1, 5):
                nota = float(input(f"Nota do {bimestre}º bimestre: "))
                notas.append(nota)

            # Criação da instância (Objeto Aluno)
            novo_aluno = Aluno(nome=nome, idade=idade, notas=notas)
            
            # Adiciona o objeto aluno dentro do objeto turma
            turma.adicionar(novo_aluno)
            print(f"\n✔ {novo_aluno.nome} cadastrado(a) com sucesso!")

        elif opcao == "2":
            # Delega a responsabilidade de exibição inteiramente para o objeto turma
            turma.resumo()
            if turma.alunos:
                input("\nPressione Enter para voltar ao menu...")

        elif opcao == "3":
            print("\nSaindo do sistema... Até logo, Professor!")
            break

        else:
            print("\n⚠ Opção inválida! Escolha 1, 2 ou 3.")


if __name__ == "__main__":
    main()