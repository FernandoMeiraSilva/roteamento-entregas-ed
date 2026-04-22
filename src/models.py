# src/models.py

class Pedido:
    """
    Classe que representa um pedido de entrega no sistema.
    """
    def __init__(self, id_pedido, endereco, coordenadas, horario, prioridade="normal"):
        self.id_pedido = id_pedido
        self.endereco = endereco
        self.coordenadas = coordenadas  # Ex: tuple (latitude, longitude)
        self.horario = horario
        self.prioridade = prioridade.lower() # Converte para minúsculo (alta ou normal)

    def __str__(self):
        """Formata como o pedido será exibido na tela."""
        return f"Pedido {self.id_pedido} | Prioridade: {self.prioridade.upper()} | Destino: {self.endereco}"


class Entregador:
    """
    Classe que representa um entregador da empresa.
    """
    def __init__(self, id_entregador, nome):
        self.id_entregador = id_entregador
        self.nome = nome
        self.disponivel = True  # O entregador começa livre
        self.pedido_atual = None # Não tem pedido no momento

    def pegar_pedido(self, pedido):
        """Atribui um pedido ao entregador e muda seu status para ocupado."""
        self.pedido_atual = pedido
        self.disponivel = False
        print(f"[{self.nome}] saiu para entregar: {pedido}")

    def finalizar_entrega(self):
        """Finaliza a entrega atual e deixa o entregador livre novamente."""
        if self.pedido_atual:
            pedido_entregue = self.pedido_atual
            self.pedido_atual = None
            self.disponivel = True
            print(f"[{self.nome}] finalizou a entrega com sucesso e está livre.")
            return pedido_entregue
        else:
            print(f"[{self.nome}] não tem nenhuma entrega em andamento.")
            return None

    def __str__(self):
        status = "Disponível" if self.disponivel else f"Em Entrega (Pedido {self.pedido_atual.id_pedido})"
        return f"ID {self.id_entregador}: {self.nome} ({status})"
