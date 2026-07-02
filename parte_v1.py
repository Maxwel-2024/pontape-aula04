# --- Entrada de Dados ---
nome = input("Nome do aluno(a): ")
nota = float(input("Nota (0 a 10): "))

# --- Regra de Negócio (Validação simples) ---
# Garante que a nota está no intervalo correto
if nota < 0 or nota > 10:
    situacao = "Nota inválida! Insira um valor entre 0 e 10."
else:
    # Critério da V1: aprova com nota maior ou igual a 5
    if nota >= 5:
        situacao = "Aprovado(a)"
    else:
        situacao = "Reprovado(a)"

# --- Saída de Dados (Boletim) ---
print("\n" + "="*30)
print(f"      BOLETIM DE {nome.upper()}      ")
print("="*30)
print(f"Nota Final: {nota:.1f}")
print(f"Situação:   {situacao}")
print("="*30)