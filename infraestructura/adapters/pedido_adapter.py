from application.ports.pedido_port import PedidoPort
from domain.pedido import Pedido

class PedidoAdapter(PedidoPort):

    def __init__(self):
        self.pedidos = []

    def crear(self, pedido: Pedido):
        self.pedidos.append(pedido)
        return pedido

    def obtener(self, idpedido: int):
        return next((p for p in self.pedidos if p.idpedido == idpedido), None)

    def eliminar(self, idpedido: int):
        pedido = self.obtener(idpedido)
        if pedido:
            self.pedidos.remove(pedido)
            return True
        return False
