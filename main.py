from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from heart_generator import HeartGenerator

app = FastAPI()

generator = HeartGenerator()


@app.get("/", response_class=HTMLResponse)
def root():
    return """
    <html>
        <head>
            <title>Desafio Secreto</title>
            <style>
                body { font-family: sans-serif; text-align: center; padding-top: 50px; background: #2c3e50; color: white; }
                .card { border: 2px solid #e74c3c; display: inline-block; padding: 20px; border-radius: 10px; }
                code { background: #34495e; padding: 5px; border-radius: 5px; }
            </style>
        </head>
        <body>
            <div class="card">
                <h1>Obtenha 500 pontos!</h1>
                <p>E descubra a forma secreta...</p>
                <p>Dica: <code>GET /point</code></p>
            </div>
        </body>
    </html>
    """


@app.get("/point")
def get_point():
    return generator.next_point()