
#Classe pai - Superclass()
class PizzaPadrao:
    def __init__(self, sabor, tamanho, preco, ingredientes):
        self.sabor = sabor
        self.tamanho = tamanho
        self.preco = preco
        self.ingredientes = ingredientes

    def mostrar_detalhes(self):
        print(f'''
        -- Detalhes da Pizza --
        Sabor: {self.sabor}
        Tamanho: {self.tamanho}
        Preço: R${self.preco:.2f}
        Ingredientes: {self.ingredientes}
        ''')

# Criando as instâncias corretamente
pizza1_calabresa = PizzaPadrao("Calabresa", "Pequeno", 50.00, ["Tomate", "Orégano"])
pizza2_marguerita = PizzaPadrao("Mussarela", "Médio", 55.00, ["Tomate", "Orégano", "Queijo"])

# Chamando o método mostrar_detalhes
pizza1_calabresa.mostrar_detalhes()
pizza2_marguerita.mostrar_detalhes()
