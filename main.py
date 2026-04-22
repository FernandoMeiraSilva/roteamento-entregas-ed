import os
from src.manager import SistemaRoteamento

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title):
    print("=" * 60)
    print(f"{title:^60}")
    print("=" * 60)

def main():
    sistema = SistemaRoteamento()
    
    while True:
        clear_screen()
        print_header("SISTEMA DE ROTEAMENTO DE ENTREGAS - CUIABÁ / VG")
        print("\n1. Inserir Novo Pedido")
        print("2. Listar Pedidos Pendentes (Fila)")
        print("3. Atribuir Pedido a Entregador")
        print("4. Finalizar Entrega")
        print("5. Consultar Histórico de Entregas (Pilha)")
        print("6. Ver Status dos Entregadores")
        print("0. Sair")
        
        choice = input("\nEscolha uma opção: ")

        if choice == "1":
            print_header("NOVO PEDIDO")
            address = input("Endereço: ")
            try:
                lat = float(input("Latitude: "))
                lon = float(input("Longitude: "))
            except ValueError:
                print("Coordenadas inválidas. Usando (0,0) como padrão.")
                lat, lon = 0.0, 0.0
            
            priority = input("Prioridade (Alta/Normal): ").strip()
            sistema.receber_novo_pedido(address, (lat, lon), priority)
            input("\nPressione Enter para continuar...")

        elif choice == "2":
            sistema.listar_pedidos_pendentes()
            input("\nPressione Enter para continuar...")

        elif choice == "3":
            print_header("ATRIBUIR PEDIDO")
            sistema.atribuir_pedido()
            input("\nPressione Enter para continuar...")

        elif choice == "4":
            print_header("FINALIZAR ENTREGA")
            sistema.status_entregadores()
            try:
                c_id = int(input("\nInforme o ID do entregador para finalizar: "))
                sistema.finalizar_entrega(c_id)
            except ValueError:
                print("ID inválido.")
            input("\nPressione Enter para continuar...")

        elif choice == "5":
            sistema.consultar_historico()
            input("\nPressione Enter para continuar...")

        elif choice == "6":
            sistema.status_entregadores()
            input("\nPressione Enter para continuar...")

        elif choice == "0":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida!")
            input("\nPressione Enter para continuar...")

if __name__ == "__main__":
    main()
