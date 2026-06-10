texto = """
A Inteligência Artificial é uma área da computação que estuda como criar sistemas
capazes de realizar tarefas que normalmente exigiriam inteligência humana.

Entre as aplicações mais comuns estão reconhecimento de voz, tradução automática,
recomendação de conteúdo e carros autônomos.

O aprendizado de máquina permite que sistemas aprendam com dados sem serem
explicitamente programados para cada tarefa.

Redes neurais artificiais são inspiradas no funcionamento do cérebro humano e são
a base dos modelos de linguagem modernos como o GPT e o BERT.

O processamento de linguagem natural é responsável por fazer computadores
entenderem e gerarem texto em linguagem humana.
"""


def dividir_texto(texto, tamanho_chunk=500):
    chunks = []
    inicio = 0

    while inicio < len(texto):
        fim = inicio + tamanho_chunk
        pedaco = texto[inicio:fim]
        chunks.append(pedaco)
        inicio = fim

    return chunks


chunks = dividir_texto(texto)

print(f"Total de chunks: {len(chunks)}")
print()
print("Primeiro chunk:")
print(chunks[0])
print()
print("Último chunk:")
print(chunks[-1])
