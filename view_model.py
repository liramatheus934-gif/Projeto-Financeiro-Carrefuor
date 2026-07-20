from model import SuspeitoModel

class SuspeitoViewModel:
    def __init__(self):
        self.model = SuspeitoModel()
        # O "Estado": Aqui ficam os dados que a View vai observar
        self.lista_suspeitos = []
        self.mensagem_status = ""
        self.contador_casos = 0

    def atualizar_dados(self):
        """Transforma dados brutos do Model em dados prontos para a View"""
        dados = self.model.listar_todos()
        # Formata os dados (Lógica de Apresentação)
        self.lista_suspeitos = [f"SUSPEITO: {s[1]} | CRIME: {s[2]}" for s in dados]
        self.contador_casos = len(dados)
        self.mensagem_status = "Base de dados atualizada com sucesso!"

    def adicionar_novo(self, nome, crime):
        if nome and crime:
            self.model.salvar_no_banco(nome, crime)
            self.atualizar_dados() # Atualiza o estado interno
        else:
            self.mensagem_status = "Erro: Dados incompletos!"

# Aqui é a criação da nova função para o ALERTA
    def verificar_alerta_casos(self):
        """Regra de apresentação que monitora a quantidade de casos"""
        if self.contador_casos > 5:
            self.mensagem_status = "ALERTA: Muitos casos!"