from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Board Games API")

games = [
    {
        "id": 1,
        "title": "Bunker",
        "genre": "SocialnayaNacelenaNaBltfItp",
        "players": 8,
    },
    {
        "id": 2,
        "title": "Monopoly",
        "genre": "Economics",
        "players": 4,
    },
    {
        "id": 3,
        "title": "Imadjum",
        "genre": "Crytaya",
        "players": 6,
    },
]


class GameCreate(BaseModel):
    title: str
    genre: str
    players: int

class Game(BaseModel):
    id: int
    title: str
    genre: str
    players: int

@app.get("/games", response_model=list[Game])
def get_games():
    return games

@app.post("/games", response_model=Game, status_code=201)
def create_game(game: GameCreate):
    max_id = 0
    for saved_game in games:
        if saved_game["id"] > max_id:
            max_id = saved_game["id"]

    new_game = game.model_dump()
    new_game["id"] = max_id + 1
    games.append(new_game)
    return new_game

@app.put("/games/{game_id}", response_model=Game)
def update_game(game_id: int, game: GameCreate):
    for index, saved_game in enumerate(games):
        if saved_game["id"] == game_id:
            updated_game = game.model_dump()
            updated_game["id"] = game_id
            games[index] = updated_game
            return updated_game
    raise HTTPException(status_code=404, detail="Игрушку не нашли")

@app.delete("/games/{game_id}", response_model=Game)
def delete_game(game_id: int):
    for index, saved_game in enumerate(games):
        if saved_game["id"] == game_id:
            deleted_game = games.pop(index)
            return deleted_game
    raise HTTPException(status_code=404, detail="Игрушку не нашли")

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
