from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
import sys
import os

app = Flask (__name__)
CORS(app)

#--- Configurando GEMINI---
#Irá buscar a chave da API da variável de ambiente definida
API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyD71PSwadL3ZzNEQt8d-TuXYeW5Kcaqs58")
if not API_KEY == "AIzaSyD71PSwadL3ZzNEQt8d-TuXYeW5Kcaqs58":
    print("ERRO FATAL: Variável GEMINI_API_KEY não definida.")
    sys.exit(1)
try:
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel(model_name='gemini-2.5-flash')
    print("Modelo GEMINI 1.5 Flash configurado com sucesso.")
except Exception as e:
    print(f"Erro na configuração do GEMINI: {e}")
    sys.exit(1) 
    
@app.route('/ask_gemini' ,methods=['POST'])
def ask_gemini():
    data = request.get_json()
    user_prompt = data.get('prompt')
    
    if not user_prompt:
        return jsonify({"error": "Nenhuma pergunta fornecida no body de requisição"}), 400
    print(f"-> Recebido prompt do FrontEnd: {user_prompt}")
    
    try:
        response = model.generate_content(user_prompt)
        return jsonify({
            "response": response.text
    })
    except Exception as e:
        print(f"Erro na geração de conteúdo: {e}")
        return jsonify({
        "error": "Erro ao se comunicar com o GEMINI"
    }), 500
if __name__ == '__main__':
    app.run(debug=True,port=5000)

    