"""
Código criado para suportar dicionários "ligados"
possibilitando passar para o próximo elemento como se
fosse uma lista
"""

from typing import Generic, TypeVar

T = TypeVar("T")

class LinkedDict(Generic[T]):
    """ Representa um dicionário linkado """
    def __init__(self):
        self._data: dict[str, T] = {}
        self._next: dict[str, str] = {}

        # não haverá função para retirar elementos
        self._current: str | None = None
        self._head: str
        self._tail: str

    def append(self, new_key: str, value: T) -> None:
        if new_key in self._data:
            raise ValueError("duplicate key")

        if not self._data:
            self._current = new_key     # o elemento atual só fica vazio na primeria inserção
            self._head = new_key
            self._tail = new_key
            self._next[new_key] = new_key

        self._next[self._tail] = new_key    # faz a calda atual apontar para o novo elemento
        self._tail = new_key    # atualiza a calda com o novo elemento
        self._next[self._tail] = self._head     # adiciona a nova calda e faz ela apontar para a cabeça
        self._data[new_key] = value     # guarda o novo valor

    def get(self, key: str) -> T | None:
        return self._data.get(key)
    
    def get_current(self) -> T | None:
        if self._current is not None:
            return self._data[self._current]
        
        return None    
    
    def next(self) -> None:
        if self._current is not None:
            self._current = self._next[self._current]