from flask import Flask, render_template, redirect, request
import json

app = Flask(__name__)

def carregar_jogos():
    with open('jogos.json', 'r', encoding='utf-8') as f:
        jogos_data = json.load(f)
    return jogos_data

def salvar_jogos(jogos):
    with open('jogos.json', 'w', encoding='utf-8') as f:
        json.dump(jogos, f, ensure_ascii=False, indent=4)

def carregar_views():
    with open('views.json', 'r') as f:
        views_data = json.load(f)
    return views_data

def salvar_views(views):
    with open('views.json', 'w', encoding='utf-8') as f:
        json.dump(views, f, indent=4)


@app.route('/')
def home():
    
    jogos = carregar_jogos()
    views = carregar_views()
    
    return render_template('index.html', jogos=jogos, views=views)

@app.route('/views')
def views():
    return 'Views page'

@app.route('/assistir/<string:jogo_id>')
def ver_jogo(jogo_id):
    jogos = carregar_jogos()
    views = carregar_views()
    jogo = next((j for j in jogos if j['id'] == jogo_id), None)
    if not jogo:
        return 'Jogo não encontrado'
    
    titulo = jogo['titulo']
    if titulo in views:
        views[titulo] += 1
    else:
        views[titulo] = 1
    salvar_views(views)
    return render_template('jogo.html', jogo=jogo, views=views[titulo])

@app.route('/cadastro')
def cadastro():
    return render_template('cadastro.html')

@app.route('/salvarjogo', methods=['POST'])
def salvar_jogo():
    titulo = request.form['titulo']
    categoria = request.form['categoria']
    imagem = request.form['imagem']

    jogos = carregar_jogos()
    novo_jogo = {
        "id": len(jogos) + 1,
        "titulo": titulo,
        "categoria": categoria,
        "imagem": imagem
    }
    jogos.append(novo_jogo)
    salvar_jogos(jogos)

    return redirect('/')

@app.route('/remover/<id>')
def remover_jogo(id):

    jogos = carregar_jogos()

    novos_jogos = []

    for jogo in jogos:
        if str(jogo["id"]) != str(id):
            novos_jogos.append(jogo)

    salvar_jogos(novos_jogos)

    return redirect('/')

app.run(debug=True)