from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

context = [
        {"id": 1, "nome": "Ana", "presente": True},
        {"id": 2, "nome": "Carlos", "presente": False},
        {"id": 3, "nome": "Daniel", "presente": True},
        {"id": 4, "nome": "Pedro", "presente": False},
        {"id": 5, "nome": "Renato", "presente": True},
        {"id": 6, "nome": "Sandro", "presente": False}
    ]

@app.get("/index", response_class=HTMLResponse)
async def home(request: Request):
    

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"context": context}
    )




@app.post("/adicionar")
async def adicionar(request: Request):

    form = await request.form()
    nome = form.get("nome")


    novo_id = len(context) + 1

    context.append({
        "id": novo_id,
        "nome": nome,
        "presente": False
    })

    return RedirectResponse(url="/index", status_code=303)