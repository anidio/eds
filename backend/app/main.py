from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Olheiro AI - O Pulo do Gato")

# Libera o Front-end para acessar o Back-end
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health_check():
    return {"status": "Online", "msg": "Bora ganhar esse hackathon!"}

# Aqui você vai importar as rotas depois
# app.include_router(insights_router)