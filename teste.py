class Pilha:
    def __init__(self):
        self.itens = []

    def push(self, item):
        self.itens.append(item)

    def pop(self):
        if not self.esta_vazia():
            return self.itens.pop()
        return "Pilha vazia!"

    def topo(self):
        if not self.esta_vazia():
            return self.itens[-1]
        return "Pilha vazia!"

    def esta_vazia(self):
        return len(self.itens) == 0

    def mostrar(self):
        print("Pilha:", self.itens)

p = Pilha()
p.push(10)
p.push(20)
p.push(40)
p.push('ai ai ai')
p.mostrar()
p.pop()
p.mostrar()