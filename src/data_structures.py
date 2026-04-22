# src/data_structures.py

class FilaPedidos:
    """
    Estrutura de Fila (FIFO) com suporte a Prioridade.
    """
    def __init__(self):
        self.itens = []

    def enfileirar(self, pedido):
        """
        Adiciona um novo pedido. Se for prioridade 'alta', ele é inserido 
        logo após os outros pedidos de alta prioridade que já estão na fila,
        mas antes dos pedidos 'normais'.
        """
        if pedido.prioridade == "alta":
            # Encontra a posição onde terminam os pedidos de alta prioridade
            posicao = 0
            for p in self.itens:
                if p.prioridade == "alta":
                    posicao += 1
                else:
                    break # Achou o primeiro pedido normal, para a busca
            
            # Insere o pedido de alta prioridade nessa posição exata
            self.itens.insert(posicao, pedido)
            print("🚨 Pedido de ALTA PRIORIDADE adicionado à fila!")
        else:
            # Se for normal, apenas vai para o final da fila (comportamento padrão)
            self.itens.append(pedido)
            print("📦 Pedido normal adicionado à fila.")

    def desenfileirar(self):
        """Remove e retorna o primeiro pedido da fila (o mais antigo/prioritário)."""
        if not self.esta_vazia():
            return self.itens.pop(0)
        else:
            print("A fila está vazia!")
            return None

    def esta_vazia(self):
        return len(self.itens) == 0

    def tamanho(self):
        return len(self.itens)

    def ver_primeiro(self):
        if not self.esta_vazia():
            return self.itens[0]
        return None

    def to_list(self):
        """Retorna uma cópia da lista de itens para visualização."""
        return list(self.itens)


class PilhaHistorico:
    """
    Estrutura de Pilha (LIFO - Last In, First Out)
    Utilizada para registrar o histórico de entregas. O último a entrar fica no topo.
    """
    def __init__(self):
        # Inicializa a pilha como uma lista vazia
        self.itens = []

    def empilhar(self, entrega):
        """Adiciona uma entrega finalizada ao topo do histórico (final da lista)."""
        self.itens.append(entrega)
        print("Entrega registrada no histórico.")

    def desempilhar(self):
        """
        Remove e retorna a última entrega adicionada (o topo da pilha).
        Se a pilha estiver vazia, retorna None.
        """
        if not self.esta_vazia():
            # pop() sem número remove o último elemento da lista
            return self.itens.pop()
        else:
            print("O histórico está vazio!")
            return None

    def esta_vazia(self):
        """Retorna True se o histórico estiver vazio, ou False caso contrário."""
        return len(self.itens) == 0

    def tamanho(self):
        """Retorna a quantidade de entregas no histórico."""
        return len(self.itens)

    def ver_topo(self):
        """Mostra qual foi a última entrega realizada sem removê-la."""
        if not self.esta_vazia():
            # O índice [-1] em Python acessa o último elemento da lista
            return self.itens[-1]
        return None

    def to_list(self):
        """Retorna os itens invertidos (topo primeiro) para visualização."""
        return list(reversed(self.itens))
