# Sistema de Roteamento de Entregas 🚚

## 📋 Descrição do Problema
O projeto resolve um problema de roteamento de entregas urbanas para uma empresa que atua em Cuiabá e Várzea Grande (MT). Os pedidos chegam continuamente e possuem diferentes níveis de prioridade (normal e alta), exigindo um controle eficiente de distribuição para um número fixo de 3 entregadores.

## 🎯 Objetivo do Sistema
Desenvolver um sistema funcional capaz de simular a distribuição real de entregas, gerenciando o fluxo contínuo de pedidos e o status dos entregadores através da aplicação prática de Estruturas de Dados.

## 💻 Tecnologias Utilizadas
* **Linguagem:** Python 3.
* **Estruturas de Dados:** Fila (FIFO) e Pilha (LIFO) implementadas nativamente.

## ⚙️ Instruções de Execução
1. Clone este repositório em sua máquina:
   `git clone https://github.com/SEU_USUARIO/roteamento-entregas-ed.git`
2. Navegue até a pasta do projeto:
   `cd roteamento-entregas-ed`
3. Execute o arquivo principal do sistema:
   `python main.py`

## 🏗️ Estruturas de Dados Utilizadas
* **Fila (Queue - FIFO):** Utilizada para gerenciar a entrada de pedidos. Garante que os pedidos sejam atendidos por ordem de chegada, com uma adaptação para que pedidos de "alta prioridade" sejam inseridos à frente dos pedidos normais (respeitando a ordem de chegada entre os prioritários).
* **Pilha (Stack - LIFO):** Utilizada para armazenar o histórico de entregas finalizadas. Permite que as últimas entregas realizadas fiquem no topo para rápida consulta (operações mais recentes).

## 💡 Exemplos de Uso
O sistema permite realizar as seguintes operações via menu interativo:
1. Inserir pedido: Forneça o endereço e a prioridade.
2. Atribuir a entregador: O sistema busca automaticamente o próximo pedido da fila.
3. Finalizar entrega: Informe o ID do entregador (1, 2 ou 3).
4. Consultar histórico: Veja as últimas entregas realizadas.

---
*Projeto desenvolvido para a disciplina de Estrutura de Dados.*
