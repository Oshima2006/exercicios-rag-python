from sentence_transformers import SentenceTransformer

modelo = SentenceTransformer("all-MiniLM-L6-v2")

frases = [
    "O pão de queijo é originário de Minas Gerais.",
    "A Terra gira em torno do Sol.",
    "A capital da França é Paris."
]

vetores = modelo.encode(frases)

print(f"Frase: {frases[0]}")
print(f"Tamanho do vetor: {len(vetores[0])}")
print(f"Vetor: {vetores[0]}")
