# --- Inicialização do Banco de Dados (Na memória) ---
alunos = []

while True:
    # --- Exibição do Menu ---
    print("\n" + "="*30)
    print("      BOLETIM ESCOLAR      ")
    print("="*30)
    print("1. Cadastrar aluno")
    print("2. Listar todos os alunos")
    print("3. Sair")
    print("="*30)
    
    opcao = input("Opção: ")
    
    # --- Opção 1: Cadastrar Aluno ---
    if opcao == "1":
        print("\n--- Novo Cadastro ---")
        nome = input("Nome do aluno(a): ")
        
        notas = []
        for bimestre in range(1, 5):
            nota = float(input(f"Nota do {bimestre}º bimestre: "))
            notas.append(nota)
            
        media = sum(notas) / len(notas)
        
        if media >= 7:
            situacao = "Aprovado(a)"
        elif media >= 5:
            situacao = "Recuperação"
        else:
            situacao = "Reprovado(a)"
            
        # Estruturando o aluno como um dicionário
        novo_aluno = {
            "nome": nome,
            "notas": notas,
            "media": media,
            "situacao": situacao
        }
        
        # Adicionando o dicionário na nossa lista global de alunos
        alunos.append(novo_aluno)
        print(f"\n✔ {nome} cadastrado(a) com sucesso!")
        
    # --- Opção 2: Listar Alunos e Mostrar Resumo ---
    elif opcao == "2":
        if not alunos:
            print("\n⚠ Nenhum aluno cadastrado ainda.")
            continue
            
        # Contadores para o resumo da turma
        total_aprovados = 0
        total_recuperacao = 0
        total_reprovados = 0
        
        # Variáveis para rastrear maior e menor média
        # Inicializamos com valores extremos para a lógica de comparação funcionar
        maior_aluno = None
        menor_aluno = None
        
        print("\n" + "═"*40)
        print("          BOLETINS INDIVIDUAIS          ")
        print("═"*40)
        
        # Loop para listar cada aluno e fazer as contagens/comparações
        for aluno in alunos:
            print(f"Aluno(a):  {aluno['nome']}")
            print(f"Notas:     {aluno['notas']}")
            print(f"Média:     {aluno['media']:.1f}")
            print(f"Situação:  {aluno['situacao']}")
            print("-" * 30)
            
            # 1. Contagem de situações
            if aluno['situacao'] == "Aprovado(a)":
                total_aprovados += 1
            elif aluno['situacao'] == "Recuperação":
                total_recuperacao += 1
            else:
                total_reprovados += 1
                
            # 2. Lógica para encontrar o aluno com a maior média
            if maior_aluno is None or aluno['media'] > maior_aluno['media']:
                maior_aluno = aluno
                
            # 3. Lógica para encontrar o aluno com a menor média
            if menor_aluno is None or aluno['media'] < menor_aluno['media']:
                menor_aluno = aluno

        # --- Exibição do Resumo da Turma ---
        print("\n" + "═"*40)
        print("            RESUMO DA TURMA            ")
        print("═"*40)
        print(f"Total de alunos:  {len(alunos)}")
        print(f"Aprovados:        {total_aprovados}")
        print(f"Em recuperação:   {total_recuperacao}")
        print(f"Reprovados:       {total_reprovados}")
        
        if maior_aluno and menor_aluno:
            print(f"Maior média:      {maior_aluno['media']:.1f} ({maior_aluno['nome']})")
            print(f"Menor média:      {menor_aluno['media']:.1f} ({menor_aluno['nome']})")
        print("═"*40)
        
        # Pausa dramática para o usuário conseguir ler antes do menu reaparecer
        input("\nPressione Enter para voltar ao menu...")

    # --- Opção 3: Sair do Programa ---
    elif opcao == "3":
        print("\nSaindo do sistema... Até logo, Professor!")
        break
        
    # --- Tratamento de opção inválida ---
    else:
        print("\n⚠ Opção inválida! Escolha 1, 2 ou 3.")