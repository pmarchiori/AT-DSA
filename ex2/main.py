from buscador_prefixo import BuscadorPrefixo

def main():
    buscador = BuscadorPrefixo()
    
    # Carga de dados inicial: (Palavra, Peso/Popularidade)
    banco_de_palavras = [
        ("teclado", 45),
        ("tecnologia", 90),
        ("tecnico", 75),
        ("tecido", 30),
        ("computacao", 100),
        ("computador", 100), # Empate intencional de peso com 'computacao'
        ("compilador", 85),
        ("complexo", 85),    # Empate intencional de peso com 'compilador'
        ("componente", 60),
        ("compartilhar", 95),
        ("comunidade", 70),
        ("comunismo", 10),
        ("copo", 40),
        ("carro", 55)
    ]

    for palavra, peso in banco_de_palavras:
        buscador.inserir_termo(palavra, peso)
    
    print('\nBuscando prefixo "tec" (K=3):')
    resultado1 = buscador.sugerir_top_k("tec", 3)
    print(resultado1)

    print('\nBuscando prefixo "comp" (K=3):')
    resultado2 = buscador.sugerir_top_k("comp", 3)
    print(resultado2)

    print('\nBuscando prefixo "comp" (K=5):')
    resultado3 = buscador.sugerir_top_k("comp", 5)
    print(resultado3)
    
    print('\nBuscando prefixo "rogerio" (K=3):')
    resultado4 = buscador.sugerir_top_k("rogerio", 3)
    print(resultado4)

if __name__ == "__main__":
    main()