from openai import OpenAI

client = OpenAI(api_key="TU_API_KEY")

texto = "Python es un lenguaje poderoso y fácil de aprender."
respuesta = client.responses.create(
    model="gpt-4.1-mini",
    input=f"Resume este texto en una frase: {texto}"
)

print(respuesta.output_text)
