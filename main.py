class No:
    def __init__(self, nome):
        self.nome = nome
        self.anterior = None
        self.proximo = None 

class ListaDuplamenteEncadeada:
    def __init__(self):
        self.cabeca = None
        self.cauda = None

    def inserir(self, nome):
        novo = No(nome)
        if self.cabeca is None:
            self.cabeca = novo
            self.cauda = novo
        else:
            novo.anterior = self.cauda
            self.cauda.proximo = novo
            self.cauda = novo

    def buscar(self, nome):
        atual = self.cabeca
        while atual:
            if atual.nome == nome:
                return atual
            atual = atual.proximo
        return None

    def exibir_frente_para_tras(self):
        elementos = []
        atual = self.cabeca
        while atual:
            elementos.append(atual.nome)
            atual = atual.proximo
        return elementos

    def exibir_tras_para_frente(self):
        elementos = []
        atual = self.cauda
        while atual:
            elementos.append(atual.nome)
            atual = atual.anterior
        return elementos

    def exibir_lista_moradores(self):
        partes = ["None"]
        atual = self.cabeca
        while atual:
            partes.append(atual.nome)
            atual = atual.proximo
        partes.append("None")
        print(" -> ".join(partes))

    def esta_vazia(self):
        return self.cabeca is None

def menu():
    print("\n(1) Inserir morador(a)")
    print("(2) Buscar vizinhos de um dado morador")
    print("(3) Ver moradores cujos vizinhos foram buscados")
    print("(4) Finalizar execução")


def op_inserir(moradores):
    nome = input("Digite o nome do(a) morador(a) a ser inserido: ").strip()
    moradores.inserir(nome)
    moradores.exibir_lista_moradores()

def op_buscar_vizinhos(moradores, historico):
    nome = input("Digite o nome do(a) morador(a) cujos vizinhos devem ser recuperados: ").strip()

    no = moradores.buscar(nome)

    if no is None:
        print(f"Morador(a) '{nome}' não encontrado(a) na lista.")
        return

    vizinho_esq = no.anterior.nome if no.anterior else "[inexistente]"
    vizinho_dir = no.proximo.nome if no.proximo else "[inexistente]"

    # Exibe vizinhos conforme o caso
    if no.anterior and no.proximo:
        print(f"Os(As) vizinhos(as) do(a) morador(a) {nome} são {vizinho_esq} e {vizinho_dir}")
    elif no.anterior:
        print(f"Os(As) vizinhos(as) do(a) morador(a) {nome} são {vizinho_esq} e [inexistente]")
    elif no.proximo:
        print(f"Os(As) vizinhos(as) do(a) morador(a) {nome} são [inexistente] e {vizinho_dir}")
    else:
        print(f"O(A) morador(a) {nome} não possui vizinhos.")
     
    # Adiciona ao histórico de buscas
    historico.inserir(nome)

def op_ver_historico(historico):
    if historico.esta_vazia():
        print("Nenhuma busca foi realizada até o momento.")
        return

    frente = historico.exibir_frente_para_tras()
    tras = historico.exibir_tras_para_frente()

    print("Os moradores cujos vizinhos foram pesquisados são:")
    print(", ".join(frente))
    print("Na ordem inversa:")
    print(", ".join(tras))

def main():
    moradores = ListaDuplamenteEncadeada()
    historico = ListaDuplamenteEncadeada()

    while True:
        menu()
        opcao = input("Digite sua opção: ").strip()

        if opcao == "1":
            op_inserir(moradores)
        elif opcao == "2":
            op_buscar_vizinhos(moradores, historico)
        elif opcao == "3":
            op_ver_historico(historico)
        elif opcao == "4":
            print("Até logo.")
            break
        else:
            print("Opção inválida. Por favor, escolha entre 1 e 4.")


if __name__ == "__main__":
    main()