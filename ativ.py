from abc import ABC, abstractmethod

# 1. Classe Abstrata
class Paciente(ABC):
    def __init__(self, nome, cpf):
        self.nome = nome
        # 2. Atributo Privado (Encapsulamento)
        self.__cpf = None 
        self.cpf = cpf  # Chama o setter para validação

    @property
    def cpf(self):
        return self.__cpf

    # 5. Validação via Setter
    @cpf.setter
    def cpf(self, valor):
        if len(str(valor)) == 11:
            self.__cpf = valor
        else:
            raise ValueError("CPF Inválido! Deve conter 11 dígitos.")

    # 4. Método para Polimorfismo
    @abstractmethod
    def definir_prioridade(self):
        pass

# 3. Subclasses (Herança)
class Idoso(Paciente):
    def definir_prioridade(self):
        return "Prioridade Amarela (Intermediária)"

class Emergencia(Paciente):
    def definir_prioridade(self):
        return "Prioridade Vermelha (Imediata)"

# Execução e Polimorfismo
fila = [
    Idoso("João Silva", "12345678901"),
    Emergencia("Maria Souza", "98765432100"),
    Idoso("Ana Costa", "11122233344")
]

print("--- Processando Fila de Atendimento ---")
for p in fila:
    # O polimorfismo ocorre aqui: o mesmo método age de formas diferentes
    print(f"Paciente: {p.nome} | {p.definir_prioridade()}")