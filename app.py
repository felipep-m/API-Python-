from flask import Flask, jsonify, request

app = Flask (__name__)

livros = [
    {
    
        "id": 1,
        "titulo": "O Senhor dos Anéis",
        "autor": "J.R.R. Tolkien",
    },
    {
        "id": 2,
        "titulo" : "Harry Potter",
        "autor" : "J.K. Rowling",
    },
    {
        "id": 3,
        "titulo" : "POder de poder ",
        "autor" : "POderoso PODER", 
    },
]

#Consultar todos os livros 

@app.route('/livros',methods=['GET'])
def obter_livros():
    return jsonify(livros)

#Consultar um livro por id

@app.route('/livros/<int:id>',methods=['GET'])
def obter_livro_por_id(id):
    for livro in livros:
        if livro.get('id') == id:
            return jsonify(livro)

#Editar um livro por id

@app.route('/livros/<int:id>',methods=['PUT'])
def editar_livro_por_id(id):
    livro_alterado = request.get_json()
    for indice,livro in enumerate(livros):
        if livro.get('id') == id:
            livros [indice].update(livro_alterado)
            return jsonify(livros[indice])

#criar um livro com id, título e autor

@app.route('/livros',methods=['POST'])
def criar_livros():
    novo_livro = request.get_json()
    livros.append(novo_livro)
    return jsonify(livros)

#Excluir um livro por id

@app.route('/livros/<int:id>',methods=['DELETE'])
def excluir_livros(id):
    for indice,livro in enumerate(livros):
        if livro.get('id') == id:
            del livros[indice]
            
    return jsonify(livros)
    
    
app.run(port=5000,host='localhost',debug=True)