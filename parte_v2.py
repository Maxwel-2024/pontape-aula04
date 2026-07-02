# --- Entrada de Dados (Identificação) ---
nome = input("Nome do aluno(a): ")

# Inicializa a lista vazia para armazenar as 4 notas
notas = []

# --- Loop para capturar as 4 notas ---
# range(1, 5) vai gerar os números 1, 2, 3 e 4
for bimestre in range(1, 5):
    nota = float(input(f"Nota do {bimestre}º bimestre: "))
    notas.append(nota)  # Adiciona a nota digitada ao final da lista

# --- Cálculos (Média) ---
# sum(notas) soma todos os elementos; len(notas) descobre a quantidade (que será 4)
media = sum(notas) / len(notas)

# --- Regra de Negócio (Classificação com if/elif/else) ---
if media >= 7:
    situacao = "Aprovado(a)"
elif media >= 5:
    situacao = "Recuperação"
else:
    situacao = "Reprovado(a)"

# --- Saída de Dados (Boletim) ---
print("\n" + "="*40)
print(f"       BOLETIM DE {nome.upper()}       ")
print("="*40)
print(f"Notas:    {notas}")
print(f"Média:    {media:.1f}")
print(f"Situação: {situacao}")
print("="*40)