from domain.pedido import Pedido
from application.ports.pedido_port import PedidoPort

class PedidoService:

    def __init__(self, repo: PedidoPort):
        self.repo = repo

    def crear_pedido(self, pedido: Pedido):
        return self.repo.crear(pedido)

    def obtener_pedido(self, idpedido: int):
        return self.repo.obtener(idpedido)

    def eliminar_pedido(self, idpedido: int):
        return self.repo.eliminar(idpedido)
