from sentence_transformers import SentenceTransformer
from scipy.spatial.distance import cosine

modelo = SentenceTransformer("all-MiniLM-L6-v2")

fatos = [
    "O pão de queijo é originário de Minas Gerais.",
    "A Terra gira em torno do Sol.",
    "A capital da França é Paris.",
    "A água ferve a 100 graus Celsius ao nível do mar.",
    "O Brasil tem 26 estados e 1 distrito federal."
]

vetores_dos_fatos = modelo.encode(fatos)

pergunta = input("Digite sua pergunta: ")

vetor_da_pergunta = modelo.encode(pergunta)

melhor_fato = None
menor_distancia = float("inf")

for i, vetor in enumerate(vetores_dos_fatos):
    distancia = cosine(vetor_da_pergunta, vetor)
    if distancia < menor_distancia:
        menor_distancia = distancia
        melhor_fato = fatos[i]

print()
print(f"Fato mais parecido com sua pergunta:")
print(melhor_fato)
