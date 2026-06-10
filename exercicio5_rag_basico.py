from sentence_transformers import SentenceTransformer
from scipy.spatial.distance import cosine
from groq import Groq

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

cliente = Groq(api_key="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")

resposta = cliente.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": f"Você é um assistente prestativo. Responda à pergunta do usuário baseando-se EXCLUSIVAMENTE neste contexto: {melhor_fato}"
        },
        {
            "role": "user",
            "content": pergunta
        }
    ]
)

print()
print(resposta.choices[0].message.content)
