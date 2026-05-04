##kaike  /  gabriel alves

class Item:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def subtotal(self):
        return self.preco * self.quantidade

    def __str__(self):
        return f"{self.nome} - R${self.preco:.2f} x {self.quantidade}"


class Pedido:
    def __init__(self):
        self.lista_itens = []
        self.taxa = 10
        self._status = "recebido"

    def adicionar_item(self, item):
        self.lista_itens.append(item)

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, novo_status):
        ordem = ["recebido", "em preparo", "saiu", "entregue"]

        if ordem.index(novo_status) == ordem.index(self._status) + 1:
            self._status = novo_status
        else:
            print("Não pode mudar para esse status agora.")

    def cancelar(self):
        if self._status == "recebido":
            self._status = "cancelado"
            print("Pedido cancelado.")
        else:
            print("Não pode cancelar agora.")

    def subtotal(self):
        soma = 0
        for item in self.lista_itens:
            soma += item.subtotal()
        return soma

    def total(self):
        return self.subtotal() + self.taxa

    def __str__(self):
        texto = "Pedido:\n"

        for item in self.lista_itens:
            texto += str(item) + "\n"

        texto += f"Subtotal: R${self.subtotal():.2f}\n"
        texto += f"Taxa: R${self.taxa:.2f}\n"
        texto += f"Total: R${self.total():.2f}\n"
        texto += f"Status: {self.status}"

        return texto


# teste
item1 = Item("Hamburguer", 25, 2)
item2 = Item("Refrigerante", 8, 1)

pedido = Pedido()
pedido.adicionar_item(item1)
pedido.adicionar_item(item2)

print(pedido)

pedido.status = "em preparo"
pedido.status = "saiu"

print("\nDepois da mudança de status:")
print(pedido)