import time
import random
import matplotlib.pyplot as plt
from typing import List

# =================================================================
# 1. Implementação dos Algoritmos de Ordenação
# =================================================================

# --- Insertion Sort ---
def insertion_sort(arr: List[int]):
    """Ordena a lista 'arr' usando o algoritmo Insertion Sort."""
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        # Move os elementos de arr[0..i-1] que são maiores que key
        # para uma posição à frente de sua posição atual
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# --- Bubble Sort ---
def bubble_sort(arr: List[int]):
    """Ordena a lista 'arr' usando o algoritmo Bubble Sort."""
    n = len(arr)
    for i in range(n):
        # O último i elementos já estão no lugar
        swapped = False
        for j in range(0, n - i - 1):
            # Percorre a lista de 0 a n-i-1. Troca se o elemento
            # encontrado for maior que o próximo elemento
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # Se nenhum elemento foi trocado, a lista está ordenada
        if not swapped:
            break
    return arr

# --- Quick Sort ---
def quick_sort(arr: List[int]):
    """Função principal para chamar o Quick Sort recursivo."""
    def _quick_sort(items, low, high):
        if low < high:
            # pi é o índice de particionamento, items[pi] está agora no lugar
            pi = partition(items, low, high)
            _quick_sort(items, low, pi - 1)  # Ordena antes do particionamento
            _quick_sort(items, pi + 1, high) # Ordena depois do particionamento

    def partition(items, low, high):
        # Escolhe o pivô (aqui, o último elemento)
        pivot = items[high]
        i = low - 1  # Índice do menor elemento

        for j in range(low, high):
            # Se o elemento atual for menor ou igual ao pivô
            if items[j] <= pivot:
                i = i + 1
                items[i], items[j] = items[j], items[i] # Troca
        
        items[i + 1], items[high] = items[high], items[i + 1] # Troca o pivô
        return i + 1

    # Cria uma cópia para ordenar, pois o Quick Sort é in-place
    temp_arr = arr[:]
    _quick_sort(temp_arr, 0, len(temp_arr) - 1)
    return temp_arr

# =================================================================
# 2. Funções de Teste e Comparação
# =================================================================

def medir_tempo(algoritmo, dados: List[int]) -> float:
    """Mede o tempo de execução de um algoritmo de ordenação."""
    # Cria uma cópia dos dados para garantir que a ordenação seja feita na mesma lista
    # (importante para medir o tempo do Quick Sort, que é in-place)
    dados_para_ordenar = dados[:] 
    
    start_time = time.perf_counter() # Melhor para medição de desempenho
    algoritmo(dados_para_ordenar)
    end_time = time.perf_counter()
    
    # Retorna o tempo em milissegundos (ms) para facilitar a leitura
    return (end_time - start_time) * 1000 

def gerar_dados_aleatorios(tamanho: int) -> List[int]:
    """Gera uma lista de números inteiros aleatórios."""
    # Números aleatórios de 1 a 1000
    return [random.randint(1, 1000) for _ in range(tamanho)]

# =================================================================
# 3. Execução da Comparação e Geração de Resultados
# =================================================================

TAMANHOS = [20, 200, 500] # Conjuntos a serem testados
ALGORITMOS = {
    "INSERTION": insertion_sort,
    "BUBBLE": bubble_sort,
    "QUICK": quick_sort
}

resultados_ms = {
    "INSERTION": [],
    "BUBBLE": [],
    "QUICK": []
}

print("--- Iniciando a Comparação de Desempenho (Tempo em Milissegundos) ---")

for tamanho in TAMANHOS:
    # 1. Gera o conjunto de dados base
    dados = gerar_dados_aleatorios(tamanho)
    
    print(f"\nTestando com N = {tamanho} números...")
    
    for nome, func in ALGORITMOS.items():
        # 2. Mede o tempo de execução
        tempo = medir_tempo(func, dados)
        
        # 3. Armazena o resultado
        resultados_ms[nome].append(tempo)
        
        # 4. Imprime o resultado
        print(f"  {nome} Sort: {tempo:.6f} ms") # 6 casas decimais para precisão

# =================================================================
# 4. Apresentação da Tabela (Formato solicitado)
# =================================================================

print("\n\n--- Tabela de Saída ---")

# Cria as linhas do cabeçalho
header = "| Método | Conj. 20 números (ms) | 200 números (ms) | 500 números (ms) |"
separator = "|--------|-----------------------|------------------|------------------|"

# Cria as linhas de dados
linha_insertion = f"| INSERTION | {resultados_ms['INSERTION'][0]:<21.6f} | {resultados_ms['INSERTION'][1]:<16.6f} | {resultados_ms['INSERTION'][2]:<16.6f} |"
linha_bubble    = f"| BUBBLE | {resultados_ms['BUBBLE'][0]:<21.6f} | {resultados_ms['BUBBLE'][1]:<16.6f} | {resultados_ms['BUBBLE'][2]:<16.6f} |"
linha_quick     = f"| QUICK | {resultados_ms['QUICK'][0]:<21.6f} | {resultados_ms['QUICK'][1]:<16.6f} | {resultados_ms['QUICK'][2]:<16.6f} |"

# Imprime a tabela formatada em Markdown
print(header)
print(separator)
print(linha_insertion)
print(linha_bubble)
print(linha_quick)

# =================================================================
# 5. Geração do Gráfico de Linha (Requer Matplotlib)
# =================================================================

def gerar_grafico(resultados, tamanhos):
    """Gera um gráfico de linha comparando o tempo de execução."""
    plt.figure(figsize=(10, 6))
    
    for nome, tempos in resultados.items():
        plt.plot(tamanhos, tempos, marker='o', label=f'{nome} Sort')
        
    plt.title('Comparação de Desempenho de Algoritmos de Ordenação')
    plt.xlabel('Tamanho do Conjunto (N)')
    plt.ylabel('Tempo de Execução (Milissegundos)')
    plt.xticks(tamanhos) # Garante que os tamanhos (20, 200, 500) sejam exibidos
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

print("\n\n--- Gerando Gráfico de Linha (Aguarde a Janela Pop-up) ---")
try:
    gerar_grafico(resultados_ms, TAMANHOS)
except ImportError:
    print("\nAVISO: A biblioteca 'matplotlib' não está instalada. Para gerar o gráfico, instale-a com: pip install matplotlib")

# FIM DO CÓDIGO