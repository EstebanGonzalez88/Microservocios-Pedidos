from abc import ABC, abstractmethod
from domain.pedido import Pedido

class PedidoPort(ABC):

    @abstractmethod
    def crear(self, pedido: Pedido):
        pass

    @abstractmethod
    def obtener(self, idpedido: int):
        pass

    @abstractmethod
    def eliminar(self, idpedido: int):
        pass
