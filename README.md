# Desafio de Automação Digital: Gestão de Peças

## 📝 Descrição do Projeto
Este projeto foi desenvolvido como parte da disciplina de Algoritmos e Lógica de Programação da UniFECAF. O objetivo é prototipar uma solução de automação digital para a indústria, substituindo a inspeção manual por um sistema lógico em Python.

O sistema avalia automaticamente a qualidade das peças, gerencia o estoque em caixas e fornece feedback visual colorido utilizando a biblioteca `colorama`.

## ⚙️ Funcionalidades
1.  **Cadastro Inteligente:** Geração automática de IDs sequenciais (auto-incremento), eliminando duplicidade.
2.  **Validação de Qualidade:** Verificação automática de peso, cor e comprimento.
3.  **Feedback Visual:** Uso de cores (**Verde** para Aprovado, **Vermelho** para Reprovado) para facilitar a leitura imediata pelo operador.
4.  **Gestão de Estoque:** Organização automática em caixas de 10 unidades.
5.  **Relatórios:** Consolidação de dados de produção e motivos de refugo.

## 📋 Regras de Negócio
Uma peça é **APROVADA** se atender a **todos** os critérios:
* **Peso:** 95g a 105g.
* **Cor:** Azul ou Verde.
* **Comprimento:** 10cm a 20cm.

Peças reprovadas têm seus motivos registrados para análise de falhas.

## 🚀 Como Rodar o Programa

### Pré-requisitos
* Python 3 instalado.
* Biblioteca `colorama` instalada.

### Passo a Passo
1.  Baixe o arquivo `main.py` (ou clone este repositório).
2.  Abra o terminal na pasta do projeto.
3.  Instale a biblioteca de cores executando:
    ```bash
    pip install colorama
    ```
4.  Execute o programa:
    ```bash
    python main.py
## 💻 Exemplos de Uso

### Exemplo 1: Peça Aprovada (Texto Verde)
*O ID é gerado automaticamente.*
**Entrada:**
```text
Digite o peso (g): 100
Digite a cor: Azul
Digite o comprimento (cm): 15

Saída do Sistema:

(Verde) Peça ID 1 cadastrada com status: Aprovado!


### Exemplo 2: Peça Reprovada (Texto Vermelho)
*O ID é gerado automaticamente.*
**Entrada:**
```text
Digite o peso (g): 200
Digite a cor: Amarelo
Digite o comprimento (cm): 15

Saída do Sistema:

(Vermelho) Peça ID 2 cadastrada com status: Reprovado!


🛠️ Tecnologias e Técnicas
Python 3: Linguagem principal.
Colorama: Biblioteca para garantir compatibilidade de cores no terminal (Windows/Linux/Mac).
Auto-incremento: Lógica para IDs únicos.
Estruturas de Dados: Manipulação de Listas e Dicionários.
✒️ Autor
Nome: Marcelo de Morais Prates
Curso: Graduação IA e Automação Digital
 	- UniFECAF