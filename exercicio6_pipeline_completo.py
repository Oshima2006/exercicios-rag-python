from sentence_transformers import SentenceTransformer
from scipy.spatial.distance import cosine
from groq import Groq

regras = """
Política de Férias
Todo colaborador tem direito a 30 dias de férias após completar 12 meses de trabalho na empresa.
As férias podem ser divididas em até 3 períodos, sendo que nenhum deles pode ser inferior a 5 dias corridos.
O colaborador deve solicitar as férias com no mínimo 30 dias de antecedência ao setor de Recursos Humanos.
O pagamento das férias deve ser realizado até 2 dias antes do início do período de descanso.

Política de Home Office
O home office é permitido para colaboradores que tenham mais de 6 meses na empresa.
Cada equipe pode definir até 2 dias por semana de trabalho remoto, conforme alinhamento com o gestor.
O colaborador em home office deve estar disponível nos mesmos horários do trabalho presencial.
É responsabilidade do colaborador garantir conexão estável e local adequado para trabalho.

Política de Benefícios
A empresa oferece vale refeição no valor de R$ 35,00 por dia útil trabalhado.
O plano de saúde é disponibilizado a partir do primeiro mês de contrato, com coparticipação de 20%.
O vale transporte é concedido para colaboradores que utilizam transporte público no trajeto casa-trabalho.
A empresa oferece auxílio creche para colaboradores com filhos de até 5 anos de idade.

Política de Ponto e Jornada
A jornada padrão de trabalho é de 8 horas diárias, totalizando 40 horas semanais.
O intervalo de almoço é de 1 hora e deve ser registrado no sistema de ponto eletrônico.
Horas extras devem ser previamente autorizadas pelo gestor e serão compensadas ou pagas com acréscimo de 50%.
Atrasos superiores a 10 minutos serão registrados e podem resultar em desconto proporcional no salário.

Política de Treinamento
A empresa disponibiliza uma plataforma de cursos online com acesso gratuito para todos os colaboradores.
Cada colaborador tem direito a 20 horas mensais de treinamento dentro do horário de trabalho.
Cursos externos podem ser custeados pela empresa mediante solicitação e aprovação do gestor e do RH.
A participação em treinamentos obrigatórios é registrada e compõe a avaliação de desempenho anual.
"""

with open("regras_empresa.txt", "w", encoding="utf-8") as f:
    f.write(regras)

with open("regras_empresa.txt", "r", encoding="utf-8") as f:
    conteudo = f.read()

chunks = []
inicio = 0
while inicio < len(conteudo):
    fim = inicio + 500
    chunks.append(conteudo[inicio:fim])
    inicio = fim

modelo = SentenceTransformer("all-MiniLM-L6-v2")

vetores_dos_chunks = modelo.encode(chunks)

pergunta = input("Digite sua pergunta: ")

vetor_da_pergunta = modelo.encode(pergunta)

distancias = []
for i, vetor in enumerate(vetores_dos_chunks):
    distancia = cosine(vetor_da_pergunta, vetor)
    distancias.append((distancia, chunks[i]))

distancias.sort(key=lambda x: x[0])

dois_melhores = distancias[0][1] + "\n" + distancias[1][1]

cliente = Groq(api_key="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")

resposta = cliente.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": f"Você é um assistente prestativo. Responda à pergunta do usuário baseando-se EXCLUSIVAMENTE neste contexto:\n{dois_melhores}"
        },
        {
            "role": "user",
            "content": pergunta
        }
    ]
)

print()
print(resposta.choices[0].message.content)
