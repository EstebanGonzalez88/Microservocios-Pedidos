from fastapi import FastAPI, HTTPException
from domain.pedido import Pedido
from infraestructura.adapters.pedido_adapter import PedidoAdapter
from application.services.pedido_service import PedidoService
import requests

app = FastAPI(title="Microservicio Pedidos")

repo = PedidoAdapter()
service = PedidoService(repo)

USUARIOS_URL = "http://127.0.0.1:8001/usuarios"

@app.post("/pedidos")
def crear_pedido(pedido: Pedido):
    # Verifica que el usuario exista
    r = requests.get(f"{USUARIOS_URL}/{pedido.idusuario}")
    if r.status_code != 200:
        raise HTTPException(status_code=400, detail="Usuario no existe")

    return service.crear_pedido(pedido)

@app.get("/pedidos/{idpedido}")
def obtener_pedido(idpedido: int):
    pedido = service.obtener_pedido(idpedido)
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return pedido

@app.delete("/pedidos/{idpedido}")
def eliminar_pedido(idpedido: int):
    if not service.eliminar_pedido(idpedido):
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return {"mensaje": "Pedido eliminado"}
