import requests, json, os, sys

API_KEY = "AIzaSyArjKvCilyxqg3a6O73mQJMd_QaczShshY"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"

def ai_terminal_assist(tarefa, contexto=""):
    prompt = f"Aja como um Engenheiro de Software Sênior. {tarefa}: {contexto}"
    payload = {"contents": [{"parts": [{"text": prompt}]}]}
    try:
        res = requests.post(URL, json=payload).json()
        return res['candidates'][0]['content']['parts'][0]['text']
    except:
        return "Erro na conexão com o núcleo neural."

def main():
    os.system('clear')
    print("--- NEURAL-SHELL V1.0 | SILVA SYSTEMS ---")
    print("1. Otimizar Código (Explique o que o arquivo faz)")
    print("2. Gerar README Profissional")
    print("3. Debugar Erro de Terminal")
    
    opcao = input("\n[SHELL]> ")
    
    if opcao == "1":
        path = input("Nome do arquivo para otimizar: ")
        with open(path, 'r') as f: code = f.read()
        print("\nAnalisando...")
        print(ai_terminal_assist("Refatore este código para melhor performance e legibilidade", code))
        
    elif opcao == "2":
        contexto = input("O que este projeto faz? ")
        readme = ai_terminal_assist("Escreva um README.md profissional e técnico para o GitHub sobre isso", contexto)
        with open("README.md", "w") as f: f.write(readme)
        print("\n[OK] README.md gerado com sucesso.")

if __name__ == "__main__":
    main()
