# src/manager.py
from datetime import datetime
from .data_structures import FilaPedidos, PilhaHistorico
from .models import Entregador, Pedido

class SistemaRoteamento:
    """
    Cérebro do sistema que integra a Fila de Pedidos, a Pilha de Histórico e os Entregadores.
    """
    def __init__(self):
        # 1. Inicializa as estruturas de dados
        self.fila_pedidos = FilaPedidos()
        self.historico_entregas = PilhaHistorico()
        
        # 2. Inicializa os 3 entregadores fixos da empresa
        self.entregadores = [
            Entregador(1, "João"),
            Entregador(2, "Maria"),
            Entregador(3, "Carlos")
        ]
        self.proximo_id_pedido = 1

    def receber_novo_pedido(self, endereco, coordenadas, prioridade):
        """Cria e adiciona um novo pedido à fila."""
        horario = datetime.now().strftime("%H:%M:%S")
        is_priority = (prioridade.lower() == "alta")
        
        novo_pedido = Pedido(
            id_pedido=self.proximo_id_pedido,
            endereco=endereco,
            coordenadas=coordenadas,
            horario=horario,
            prioridade="alta" if is_priority else "normal"
        )
        
        self.proximo_id_pedido += 1
        self.fila_pedidos.enfileirar(novo_pedido)
        return novo_pedido

    def listar_pedidos_pendentes(self):
        """Mostra todos os pedidos que estão aguardando na fila."""
        if self.fila_pedidos.esta_vazia():
            print("Não há pedidos pendentes no momento.")
        else:
            print("\n--- Fila de Pedidos Pendentes ---")
            for p in self.fila_pedidos.itens:
                print(p)
            print("---------------------------------")

    def status_entregadores(self):
        """Mostra quais entregadores estão livres e quais estão ocupados."""
        print("\n--- Status dos Entregadores ---")
        for ent in self.entregadores:
            status = "Livre" if ent.disponivel else f"Ocupado com o {ent.pedido_atual}"
            print(f"[{ent.nome}]: {status}")
        print("-------------------------------")

    def atribuir_pedido(self):
        """
        Pega o primeiro pedido da fila e atribui ao primeiro entregador disponível.
        """
        if self.fila_pedidos.esta_vazia():
            print("Não há pedidos para atribuir.")
            return

        # Procura por um entregador que esteja disponível (True)
        entregador_livre = None
        for ent in self.entregadores:
            if ent.disponivel:
                entregador_livre = ent
                break # Encontrou um livre, para de procurar

        if entregador_livre:
            # Tira o pedido da fila e entrega para o motoboy
            pedido = self.fila_pedidos.desenfileirar()
            entregador_livre.pegar_pedido(pedido)
        else:
            print("Todos os entregadores estão ocupados no momento. O pedido continuará na fila.")

    def finalizar_entrega(self, id_entregador):
        """
        Encontra o entregador pelo ID, finaliza a sua entrega atual 
        e guarda o pedido na Pilha de histórico.
        """
        for ent in self.entregadores:
            if ent.id_entregador == id_entregador:
                pedido_concluido = ent.finalizar_entrega()
                
                # Se ele realmente tinha um pedido e finalizou, vai para o histórico
                if pedido_concluido:
                    self.historico_entregas.empilhar(pedido_concluido)
                return
        
        print("Entregador não encontrado.")

    def consultar_historico(self):
        """Mostra as últimas entregas realizadas (do mais recente para o mais antigo)."""
        if self.historico_entregas.esta_vazia():
            print("Nenhuma entrega foi finalizada ainda.")
        else:
            print("\n--- Histórico de Entregas (Mais recentes primeiro) ---")
            # Inverte a lista apenas para visualização (LIFO)
            for entrega in reversed(self.historico_entregas.itens):
                print(entrega)
            print("------------------------------------------------------")
