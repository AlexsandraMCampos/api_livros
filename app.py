from flask import Flask, make_response,jsonify, request
from bd_livros import livros

# Bibliotecas
# jsonify = converte listas, dicionários, etc em arquivos json
# make_response = cria um objeto de resposta HTTP completo, ele não apenas retorna os dados, mas também permite personalizar
# cabeçalhos e status code. Essa biblioteca vai transformar o JSON em resposta HTTP

# O jsonify funciona sem o make_response, usamos ele apenas para mais controle sobre a resposta, ou seja, para obter outros status fora o 200 que é apenas a resposta do jsonify



# Instanciar o Flask (criar um objeto a partir de uma classe).
# Uma classe é como uma forma ou molde
# Uma instância é o objeto real construído a partir desse molde
app = Flask(__name__) 
app.config['JSON_SORT_KEYS'] = False
# Flask é a classe criada pela biblioteca Flask
# app é a instância dessa classe, ou seja, o objeto que representa a nossa aplicação web
# com app, consegimos configurar rotas (@app.route) e rodar o servidor (app.run())

# Instanciar é transformar uma ideia (classe) em algo real (objeto) dentro de um programa.
# Sem instânciar, vocÊ só tem o molde. Com instância, vocÊ tem o objeto funcionando de verdade.


# Rodar a API de Livros
# GET - Listar todos os livros
@app.route('/livros',methods=['GET'])
def get_livros():
    return make_response(jsonify(
        mensagem='Lista de Livros',
        dados=livros
     )
 )

# GET - Busca livro por ID
@app.route('/livros/<int:id>',methods=['GET'])
def get_livro(id):
    for livro in livros:
        if livro.get('id') == id:
            return make_response(jsonify(
                mensagem ="Livro encontrado", dados=livro))
    return make_response(jsonify(mensagem='Livro não encontrado'),404) 

# POST - Criar novo livro
@app.route('/livros',methods=['POST'])
def create_livro():
    livro = request.json
    livros.append(livro)
    return make_response(jsonify(
        mensagem ='Novo Livro adicionado com sucesso',
        dados=livro
    ),201)

# PUT - Atualizar livro (substituir todos os dados)
@app.route('/livros/<int:id>',methods=['PUT'])
def update_livro(id):
    for livro in livros:
        if livro.get('id')==id:
            novo_livro = request.json
            livro.update(novo_livro)
            return make_response(jsonify
                                 (
                                     mensagem=f'Livro id {id} atualizado com sucesso (PUT)',
                                     dados=livro
                                 ))
    return make_response(jsonify(mensagem='Livro não encontrado'),404)


# PATCH - Atualizar parcialmente um livro
@app.route('/livros/<int:id>', methods=['PATCH'])
def patch_livro(id):
    for livro in livros:
        if livro.get('id') == id:
            dados=request.json
            livro.update(dados)
            return make_response(jsonify(
                mensagem=f'Livro ID {id} atualizado com sucesso.',
                dados=livro
            ),200)
    return make_response(jsonify(
        mensagem='Livro não encontrado.'
    ),404)    

# DELETE - Remover um livro
@app.route('/livros/<int:id>', methods=['DELETE'])
def delete_livro(id):
    for livro in livros:
        if livro.get('id') == id:
            livros.remove(livro)
            return make_response(jsonify(
                mensagem=f'Livro ID {id} removido com sucesso.',
                dados= livro
            ),200)
    return make_response(jsonify(
        mensagem='Livro não encontrado'
    ),)    

# Rodar o servidor
if __name__ == "__main__": # garante que na importação os arquivos sejam executados de maneira independente
    app.run(debug=True)