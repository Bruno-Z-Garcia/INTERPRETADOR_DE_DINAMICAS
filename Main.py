import pandas as pd
from openai import OpenAI

client = 

# lê a planilha
df = pd.read_excel("Dinamicas.xlsx")

# garante que exista a coluna CAUSA e preenche NaN com string vazia
if "CAUSA" not in df.columns:
    df["CAUSA"] = ""
else:
    df["CAUSA"] = df["CAUSA"].fillna("")

print(f"🔎 {len(df)} ocorrências carregadas.\n")

# lista de causas possíveis
lista_causas = [
    "abertura de porta",
    "agricola",
    "alagamento residencia",
    "alagamento via publica",
    "animal na pista rodovias",
    "animal na pista rua",
    "apropiacao indebita",
    "aquaplanagem",
    "atropelamento culpa segurado",
    "atropelamento culpa terceiro",
    "buraco na pista",
    "cobranca de premio",
    "colisao frontal",
    "colisao lateral",
    "colisao traseira",
    "colisao veiculo estacionado",
    "comissao negativa",
    "concorrencia de apolice",
    "condicionamento da carga",
    "condominio danos",
    "contramao",
    "cratera",
    "cruza semaforo",
    "culpa segurado",
    "danos eletricos",
    "desnivel",
    "engavetamento",
    "estab comercial alagamento enchente",
    "estab comercial atos de vandalismo",
    "estab comercial colisao",
    "estab comercial furto",
    "estab comercial queda de arvore",
    "estab comercial roubo",
    "estabelecimento comercial incendio",
    "eventos naturais",
    "execucao de acordo",
    "extravio de bagagem",
    "extravio de carga",
    "falha mecanica",
    "fianca locaticia",
    "fortuito",
    "fraude",
    "furto de pertences estabelecimento comercial",
    "furto de pertences via publica ou residencia",
    "furto roubo em moradia",
    "furto roubo tentativa",
    "furto via publica",
    "garantia segurado",
    "guincho danos no transporte",
    "i p v a",
    "impacto de veiculo  colisao comercial",
    "impacto de veiculo colisao residencial",
    "incendio",
    "indenizacao indevida a terceiros",
    "indenizacao indevida ao segurado",
    "interceptacao de trajetoria",
    "invasao de pista contraria",
    "invasao preferencial",
    "marcha re",
    "multas",
    "objeto na pista rodovias",
    "objeto na pista rua",
    "oleo na pista",
    "portao eletronico",
    "previdencia",
    "queda de arvore  area publica",
    "queda de arvore area privada",
    "queda de cabos via publica",
    "queda de grade",
    "queda de mercadoria",
    "queda de muro",
    "queda de placa letreiros",
    "queda de telhado",
    "queda de vidros",
    "RE danos materiais",
    "recall",
    "recuperacao judicial",
    "rompimento pecas veiculo terceiro",
    "rotatoria",
    "roubo de mercadoria",
    "roubo via publica",
    "seguro de vida",
    "sucumbencia honorarios",
    "taxa devida",
    "tombamento de carga",
    "vandalismo",
]

for idx, row in df.iterrows():
    if not row["CAUSA"]:  # só processa se ainda estiver em branco
        din = row["DINAMICA"]
        occ = row["OCORRENCIA"]
        prompt = (
            f"Dada a seguinte dinâmica de acidente:\n\n\"{din}\"\n\n"
            f"Escolha a causa mais apropriada dentre estas opções:\n"
            + "\n".join(f"- {c}" for c in lista_causas)
            + "\n\nRetorne apenas o nome exato da causa."
        )
        # chama a API
        res = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}]
        )
        causa = res.choices[0].message.content.strip()
        df.at[idx, "CAUSA"] = causa
        print(f"✔ Processo {occ} → Causa: {causa}")

# salva o resultado
df.to_excel("Dinamicas_resultado.xlsx", index=False)
print("\n✅ Tudo pronto! Resultado salvo em ‘Dinamicas_resultado.xlsx’.")
