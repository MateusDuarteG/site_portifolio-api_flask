from flask import Flask, jsonify, request
from flask_mail import Mail, Message

app = Flask(__name__)

# Configuração do servidor de e-mail
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'mateuscp1708@gmail.com'
app.config['MAIL_PASSWORD'] = 'wtth yubq tvac cpca'  # use variáveis de ambiente!

mail = Mail(app)

# --- Rotas de agentes (mantém igual) ---
agent = [
    {'id': 1, 'Nome': 'Mateus Duarte', 'Matricula': '147884'},
    {'id': 2, 'Nome': 'Pricila Brito', 'Matricula': '1456788'},
    {'id': 3, 'Nome': 'Romeu Zelito', 'Matricula': '1456458'}
]

@app.route('/agent', methods=['GET'])
def obter_agent():
    return jsonify(agent)

@app.route('/agent/<int:id>', methods=['GET'])
def obter_agent_id(id):
    for agents in agent:
        if agents.get('id') == id:
            return jsonify(agents)

@app.route('/agent/<int:id>', methods=['PUT'])
def editar_agent_id(id):
    agent_alterado = request.get_json()
    for indice, agents in enumerate(agent):
        if agents.get('id') == id:
            agent[indice].update(agent_alterado)
            return jsonify(agent[indice])

@app.route('/agent', methods=['POST'])
def incluir_novo_agent():
    novo_agents = request.get_json()
    agent.append(novo_agents)
    return jsonify(agent)

@app.route('/agent/<int:id>', methods=['DELETE'])
def excluir_agnt(id):
    for indice, agents in enumerate(agent):
        if agents.get('id') == id:
            del agent[indice]
    return jsonify(agent)

# --- Nova rota de contato ---
@app.route('/contato', methods=['POST'])
def contato():
    nome = request.form['nome']
    email = request.form['email']
    mensagem = request.form['mensagem']

    # Enviar para você
    msg = Message('Novo contato do site',
                  sender=email,
                  recipients=['mateusdcp1708@gmail.com'])
    msg.body = f"Nome: {nome}\nEmail: {email}\nMensagem: {mensagem}"
    mail.send(msg)

    # Resposta automática
    resposta = Message('Obrigado pelo contato!',
                       sender='mateuscp1708@gmail.com',
                       recipients=[email])
    resposta.body = "Olá, recebemos sua mensagem e entraremos em contato em breve."
    mail.send(resposta)

    return jsonify({"status": "sucesso", "mensagem": "Contato enviado!"})

if __name__ == "__main__":
    app.run(debug=True)