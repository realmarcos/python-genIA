import os
from google import genai
from google.genai.errors import APIError

"""
Simula uma IA generativa usando a API do Gemini para conversação em texto.
"""

MINHA_CHAVE_SECRETA = ""

def chat_generativo_gemini():
    print("🤖 Iniciando o Chat Gemini Generativo (Modelo gemini-2.5-flash)...")
    print("-" * 50)
    print("Digite 'sair' ou 'exit' para encerrar a conversa.")
    print("-" * 50)

    try:
        client = genai.Client(api_key=MINHA_CHAVE_SECRETA)
        model_name = 'gemini-2.5-flash'
        
        chat = client.chats.create(model=model_name)

        while True:
            user_input = input("👤 Você: ")

            if user_input.lower() in ["sair", "exit"]:
                print("\n👋 Encerrando o chat. Até mais!")
                break
            
            if not user_input.strip():
                continue

            try:
                print("\n🧠 Gemini: Pensando...")
                
                response = chat.send_message(user_input)
                
                print(f"\r🧠 Gemini: {response.text}\n")

            except APIError as e:
                print(f"\n❌ Erro da API ao enviar mensagem: {e}\n")
            except Exception as e:
                print(f"\n❌ Ocorreu um erro inesperado durante a interação: {e}\n")
                break

    except APIError as e:
        print(f"\n❌ ERRO FATAL: Não foi possível inicializar o cliente Gemini. Verifique sua chave API.")
        print(f"Detalhes do erro: {e}")
    except Exception as e:
        print(f"\n❌ Ocorreu um erro inesperado durante a inicialização: {e}")

if __name__ == "__main__":
    chat_generativo_gemini()