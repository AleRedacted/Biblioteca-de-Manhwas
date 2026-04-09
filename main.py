from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Minha Biblioteca de Manhwas!")

class Livro(BaseModel):
    id: int
    titulo: str
    autor: str
    categoria: str 

biblioteca = [
    #Danmei
    {"id": 1,"titulo": "The Untamed (Mo Dao Zu Shi)", "autor": "Mo Xiang Tong Xiu", "categoria": "danmei"},
    {"id": 2, "titulo": "Heaven Official's Blessing", "autor": "Mo Xiang Tong Xiu", "categoria": "danmei"},
    {"id": 3, "titulo": "The Scum Villain's Self-Saving System", "autor": "Mo Xiang Tong Xiu", "categoria": "danmei"},
    
    #Transmigração
    {"id": 4, "titulo": "Trash of the Count's Family", "autor": "Yoo Ryeo Han", "categoria": "transmigracao"},
    {"id": 5, "titulo": "Omniscient Reader's Viewpoint", "autor": "Sing Shong", "categoria": "transmigracao"},
    {"id": 6, "titulo": "The S-Classes That I Raised", "autor": "Geunseo", "categoria": "transmigracao"},
    
    #Romance
    {"id": 7, "titulo": "Whale Star the gyeongseong mermaid", "autor": "Na Yoonhee", "categoria": "romance"},
    {"id": 8, "titulo": "Cheese in the Trap", "autor": "Soonkki", "categoria": "romance"},
    {"id": 9, "titulo": "Villain with a crush", "autor": "Seyoon", "categoria": "romance"},
    
    # Categoria: Dungeon
    {"id": 10, "titulo": "Solo Leveling", "autor": "Chugong", "categoria": "dungeon"},
    {"id": 11, "titulo": "The Beginning After The End", "autor": "TurtleMe", "categoria": "dungeon"},
    {"id": 12, "titulo": "Survival Story of a Sword King", "autor": "Soon-Q", "categoria": "dungeon"},
]

#Sugestão de livro por categoria
@app.get("/livros")
def listar_livros(categoria:Optional[str] = None):
    if categoria:
        resultado = [l for l in biblioteca if l["categoria"].lower() == categoria.lower()]
        return resultado
    return biblioteca

#caçar o livro pelo id
@app.get("/livros/{livro_id}")
def buscar_por_id(livro_id: int):
    for livro in biblioteca:
        if livro["id"] == livro_id:
            return livro
    raise HTTPException(status_code=404, detail="Livro não encontrado na biblioteca da Alessandra.")

#bota novos livros
@app.post("/livros", status_code=201)
def adicionar_livro(novo_livro: Livro):
    for livro in biblioteca:
        if livro["id"] == novo_livro.id:
            raise HTTPException(status_code=400, detail="Já existe um livro com este ID.")
    
    biblioteca.append(novo_livro.dict())
    return {"mensagem": "Livro adicionado com sucesso!", "livro": novo_livro}

#atualiza um livro
@app.put("/livros/{livro_id}")
def atualizar_livro(livro_id: int, livro_atualizado: Livro):
    for index, livro in enumerate(biblioteca):
        if livro["id"] == livro_id:
            biblioteca[index] = livro_atualizado.dict()
            return {"mensagem": "Livro atualizado com sucesso!", "livro": livro_atualizado}
    
    raise HTTPException(status_code=404, detail="Livro não encontrado para atualização.")

#Apaga livro
@app.delete("/livros/{livro_id}")
def deletar_livro(livro_id: int):
    for index, livro in enumerate(biblioteca):
        if livro["id"] == livro_id:
            biblioteca.pop(index)
            return {"mensagem": f"Livro {livro_id} removido com sucesso!"}
            
    raise HTTPException(status_code=404, detail="Não deu para deletar já que nem existe.")


    