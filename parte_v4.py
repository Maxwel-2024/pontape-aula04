# ==========================================
# 1. FUNÇÕES DE SUPORTE (ORGANIZAÇÃO)
# ==========================================

def calcular_media(notas):
    """Recebe uma lista de notas e devolve a média aritmética."""
    return sum(notas) / len(notas)


def classificar(media):
    """Recebe a média e devolve a string com a situação do aluno."""
    if media >= 7:
        return "Aprovado(a)"
    elif media >= 5:
        return "Recuperação"
    else:
        return "Reprovado(a)"


def cadastrar_aluno():
    """Pede os dados no terminal e devolve o dicionário do aluno pronto."""
    print("\n--- Novo Cadastro ---")
    nome = input("Nome do aluno(a): ")
    
    notas = []
    for bimestre in range(1, 5):
        nota = float(input(f"Nota do {bimestre}º bimestre: "))
        notas.append(nota)
        
    media = calcular_media(notas)
    situacao = classificar(media)
    
    # Monta e retorna o dicionário estruturado
    return {
        "nome": nome,
        "notas": notas,
        "media": media,
        "situacao": situacao
    }


def mostrar_boletim(aluno):
    """Recebe o dicionário de um aluno e imprime seus dados na tela."""
    print(f"Aluno(a):  {aluno['nome']}")
    print(f"Notas:     {aluno['notas']}")
    print(f"Média:     {aluno['media']:.1f}")
    print(f"Situação:  {aluno['situacao']}")
    print("-" * 30)


def mostrar_resumo(lista_alunos):
    """Recebe a lista completa de alunos e imprime o resumo estatístico da turma."""
    if not lista_alunos:
        print("\n⚠ Nenhum aluno cadastrado ainda.")
        return

    # Contadores e acumuladores
    total_aprovados = 0
    total_recuperacao = 0
    total_reprovados = 0
    maior_aluno = None
    menor_aluno = None
    
    print("\n" + "═"*40)
    print("          BOLETINS INDIVIDUAIS          ")
    print("═"*40)
    
    for aluno in lista_alunos:
        # Reutiliza a função de mostrar o boletim individual dentro do loop!
        mostrar_boletim(aluno)
        
        # Contagem
        if aluno['situacao'] == "Aprovado(a)":
            total_aprovados += 1
        elif aluno['situacao'] == "Recuperação":
            total_recuperacao += 1
        else:
            total_reprovados += 1
            
        # Lógica de Maior / Menor
        if maior_aluno is None or aluno['media'] > maior_aluno['media']:
            maior_aluno = aluno
        if menor_aluno is None or aluno['media'] < menor_aluno['media']:
            menor_aluno = aluno

    # Exibição do painel de resumo
    print("\n" + "═"*40)
    print("            RESUMO DA TURMA            ")
    print("═"*40)
    print(f"Total de alunos:  {len(lista_alunos)}")
    print(f"Aprovados:        {total_aprovados}")
    print(f"Em recuperação:   {total_recuperacao}")
    print(f"Reprovados:       {total_reprovados}")
    
    if maior_aluno and menor_aluno:
        print(f"Maior média:      {maior_aluno['media']:.1f} ({maior_aluno['nome']})")
        print(f"Menor média:      {menor_aluno['media']:.1f} ({menor_aluno['nome']})")
    print("═"*40)


# ==========================================
# 2. FLUXO PRINCIPAL (MAIN)
# ==========================================

def main():
    # Banco de dados na memória escopado dentro do main
    alunos = []

    while True:
        print("\n" + "="*30)
        print("      BOLETIM ESCOLAR      ")
        print("="*30)
        print("1. Cadastrar aluno")
        print("2. Listar todos os alunos")
        print("3. Sair")
        print("="*30)
        
        opcao = input("Opção: ")
        
        if opcao == "1":
            novo_aluno = cadastrar_aluno()
            alunos.append(novo_aluno)
            print(f"\n✔ {novo_aluno['nome']} cadastrado(a) com sucesso!")
            
        elif opcao == "2":
            mostrar_resumo(alunos)
            if alunos:
                input("\nPressione Enter para voltar ao menu...")
                
        elif opcao == "3":
            print("\nSaindo do sistema... Até logo, Professor!")
            break
            
        else:
            print("\n⚠ Opção inválida! Escolha 1, 2 ou 3.")


# Executa o programa se o arquivo for rodado diretamente
if __name__ == "__main__":
    main()