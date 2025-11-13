import os
from colorama import init, Fore, Style

# --- CONFIGURAÇÃO INICIAL ---
# O init() faz as cores funcionarem no Windows e o autoreset=True 
# reseta a cor automaticamente ao final de cada print (opcional, mas útil)
init(autoreset=True)

# Listas globais para armazenamento
todas_pecas = []       
caixas_fechadas = []   
caixa_atual = []       

# Variável para controlar o ID automático
id_sequencial = 1

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def verificar_aprovacao(peso, cor, comprimento):
    motivos = []
    # Critérios de qualidade
    if not (95 <= peso <= 105):
        motivos.append("Peso fora do padrão")
    if cor.lower() not in ['azul', 'verde']:
        motivos.append("Cor inválida")
    if not (10 <= comprimento <= 20):
        motivos.append("Comprimento fora do padrão")
    
    status = "Reprovado" if motivos else "Aprovado"
    return status, motivos

def cadastrar_peca():
    global id_sequencial 
    
    print(f"--- CADASTRO DE NOVA PEÇA (ID Gerado: {id_sequencial}) ---")
    try:
        peso = float(input("Digite o peso (g): "))
        cor = input("Digite a cor: ")
        comprimento = float(input("Digite o comprimento (cm): "))
        
        status, motivos = verificar_aprovacao(peso, cor, comprimento)
        
        nova_peca = {
            "id": id_sequencial,
            "peso": peso,
            "cor": cor,
            "comprimento": comprimento,
            "status": status,
            "motivos": motivos
        }
        
        todas_pecas.append(nova_peca)
        
        # Exibição com COLORAMA
        # Fore.GREEN = Texto Verde | Fore.RED = Texto Vermelho | Style.RESET_ALL = Voltar ao normal
        if status == "Aprovado":
            print(f"Peça ID {id_sequencial} cadastrada com status: {Fore.GREEN}{status}!{Style.RESET_ALL}")
        else:
            print(f"Peça ID {id_sequencial} cadastrada com status: {Fore.RED}{status}!{Style.RESET_ALL}")
        
        id_sequencial += 1

        # Lógica de Armazenamento em Caixas
        if status == "Aprovado":
            if len(caixa_atual) < 10:
                caixa_atual.append(nova_peca)
            
            if len(caixa_atual) == 10:
                caixas_fechadas.append(caixa_atual.copy())
                caixa_atual.clear()
                print(f"{Fore.GREEN}>> Caixa fechada com sucesso (10 peças)! Iniciando uma nova.{Style.RESET_ALL}")
                
    except ValueError:
        print("Erro: Digite valores numéricos válidos para peso e comprimento.")
    input("Pressione Enter para continuar...")

def listar_pecas():
    print("--- LISTA DE PEÇAS ---")
    if not todas_pecas:
        print("Nenhuma peça cadastrada.")
    
    for peca in todas_pecas:
        motivo_str = f" | Motivo: {', '.join(peca['motivos'])}" if peca['motivos'] else ""
        
        # Define a cor da linha baseado no status
        cor_linha = Fore.GREEN if peca['status'] == "Aprovado" else Fore.RED
        
        print(f"{cor_linha}ID: {peca['id']} | Cor: {peca['cor']} | Status: {peca['status']}{motivo_str}{Style.RESET_ALL}")
    input("Pressione Enter para continuar...")

def remover_peca():
    print("--- REMOVER PEÇA ---")
    try:
        id_remover = int(input("Digite o ID da peça para remover: "))
        encontrada = False
        
        for i, peca in enumerate(todas_pecas):
            if peca['id'] == id_remover:
                del todas_pecas[i]
                print(f"Peça ID {id_remover} removida com sucesso.")
                encontrada = True
                break
        
        if not encontrada:
            print("ID não encontrado.")
            
    except ValueError:
        print("Erro: Digite um número inteiro.")
    input("Pressione Enter para continuar...")

def listar_caixas():
    print(f"--- CAIXAS FECHADAS ({len(caixas_fechadas)}) ---")
    for i, caixa in enumerate(caixas_fechadas):
        print(f"\n[Caixa {i+1}] - 10 peças")
        ids_na_caixa = [str(p['id']) for p in caixa]
        print(f"IDs contidos: {', '.join(ids_na_caixa)}")
        
    print(f"\n[Caixa Atual (Aberta)] - {len(caixa_atual)} peças")
    if caixa_atual:
        ids_atuais = [str(p['id']) for p in caixa_atual]
        print(f"IDs contidos: {', '.join(ids_atuais)}")
    else:
        print("Vazia")
    input("Pressione Enter para continuar...")

def gerar_relatorio():
    total_aprovadas = sum(1 for p in todas_pecas if p['status'] == "Aprovado")
    total_reprovadas = sum(1 for p in todas_pecas if p['status'] == "Reprovado")
    
    print("--- RELATÓRIO FINAL ---")
    print(f"Total de Peças Processadas: {len(todas_pecas)}")
    print(f"Total Aprovadas: {Fore.GREEN}{total_aprovadas}{Style.RESET_ALL}")
    print(f"Total Reprovadas: {Fore.RED}{total_reprovadas}{Style.RESET_ALL}")
    print(f"Total de Caixas Fechadas: {len(caixas_fechadas)}")
    
    print("\nMotivos de Reprovação:")
    motivos_dict = {}
    for p in todas_pecas:
        for m in p['motivos']:
            motivos_dict[m] = motivos_dict.get(m, 0) + 1
            
    if not motivos_dict:
        print("Nenhuma reprovação registrada.")
    else:
        for m, qtd in motivos_dict.items():
            print(f"  - {m}: {qtd}")
        
    input("Pressione Enter para continuar...")

def menu():
    while True:
        limpar_tela()
        print("=== SISTEMA DE GESTÃO DE PEÇAS ===")
        print("1. Cadastrar nova peça")
        print("2. Listar peças aprovadas/reprovadas")
        print("3. Remover peça cadastrada")
        print("4. Listar caixas fechadas")
        print("5. Gerar relatório final")
        print("0. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1': cadastrar_peca()
        elif opcao == '2': listar_pecas()
        elif opcao == '3': remover_peca()
        elif opcao == '4': listar_caixas()
        elif opcao == '5': gerar_relatorio()
        elif opcao == '0': break
        else: input("Opção inválida! Pressione Enter...")

if __name__ == "__main__":
    menu()