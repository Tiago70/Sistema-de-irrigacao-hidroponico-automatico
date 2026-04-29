"""
Código responsável por executar tarefas de forma agendada,
permitindo a execução de funções em intervalos específicos.
"""

import asyncio
import heapq
from time import monotonic
from typing import Callable, Awaitable
from utils.linked_dict import LinkedDict

class Command:
    """
    Representa um comando individual do agendador, um comando pertence á
    um único trabalho e deve fazer uma única tarefa.

    Responsável por guardar as informações necessárias para execultar e
    controlar o fluxo de um comando.
    """
    def __init__(
            self,
            command_name: str,
            action: Callable[[], Awaitable[None]],
            intervals: list[int]
        ) -> None:
        self.command_name = command_name
        self.action = action
        self.intervals = intervals
        self.interval_index = 0

    def get_remaining_time(self, last_run: float) -> float:
        """ Retorna o tempo restante para rodar em segundos """
        interval = self.intervals[self.interval_index]
        next_time = max(0, last_run + interval - monotonic())

        return next_time

    def next(self) -> None:
        """ Avança para o próximo intervalo da lista """
        self.interval_index = (self.interval_index + 1) % len(self.intervals)

    def set_interval(self, new_value: list[int]):
        """ Atualiza a lista de intervalos do comando """
        self.intervals = new_value
        self.interval_index = 0

class Job:
    """
    Esta classe representa um trabalho, um trabalho pode ser composto
    de vários comandos no qual serão execultados em sequência.

    Ele será o responsável por execultar e manipular os comandos.
    """
    def __init__(self):
        self.steps: LinkedDict[Command] = LinkedDict()

        self.last_run: float = 0
        self.version: int = 0

    async def execute(self):
        """ Executa o comando atual """
        command = self.steps.get_current()
        
        if command:
            await command.action()
            self.last_run = monotonic()

    def next(self):
        """ Troca o intervalo do comando atual e passa para o próximo comando """
        command = self.steps.get_current()

        if command:
            command.next()
            self.steps.next()

    def get_remaining_time(self) -> float:
        """ Retorna o tempo absoluto em que o trabalho irá executar (em segundos) """
        command = self.steps.get_current()

        if command:
            interval = command.get_remaining_time(self.last_run)
            return monotonic() + interval
        
        # trocar por um erro interno depois
        raise RuntimeError("No commands in job")

    def update_interval(self, command_name: str, new_value: list[int]) -> bool:
        """ Atualiza o intervalo de um comando """
        command = self.steps.get(command_name)

        if command:
            command.set_interval(new_value)
            self.version += 1
            return True

        return False
    
    # método implementado para evitar erros de comparação no heapq
    def __lt__(self, other):
        if not isinstance(other, Job):
            return NotImplemented
        
        # a ordem aqui não importa, se houver dois jobs com o mesmo tempo
        # qualquer um pode ser executado
        return True

class Scheduler:
    """ Representa o agendador, responsável por controlar e executar os trabalhos """
    def __init__(self):
        self.jobs: list[Job] = []

        # guarda o tempo absoluto, a versão e o trabalho (dentro da tupla)
        self.heap: list[tuple[float, int, Job]] = []
        self.wakeup = asyncio.Event()

    async def loop(self):
        """ Loop principal para executar os trabalhos """
        while True:
            time, version, job = self.heap[0]   # o heap não estará vazio

            if version != job.version:      # pula e remove comandos antigos
                heapq.heappop(self.heap)
                continue

            remaning_t = max(0, time - monotonic())  
            try: 
                await asyncio.wait_for(self.wakeup.wait(), timeout=remaning_t)
                self.wakeup.clear()
                continue
            except asyncio.TimeoutError:
                pass
                
            await job.execute()
            heapq.heappop(self.heap)
            heapq.heappush(self.heap, (job.get_remaining_time(), job.version, job))

            job.next()

    def add_task(self, command: Command) -> None:
        """ Adiciona um comando para rodar sozinho em um trabalho """
        job = Job()
        job.steps.append(command.command_name, command)
        self.jobs.append(job)

    def add_tasks(self, commands: list[Command]) -> None:
        """ Adiciona vários comandos para rodarem em sequência em um trabalho """
        job = Job()
        for command in commands:
            job.steps.append(command.command_name, command)

        self.jobs.append(job)

    async def start_tasks(self):
        """ Roda todos os trabalhos e inicia o loop principal """
        for job in self.jobs:
            # aqui, todos os comandos irão rodar imediatamente
            heapq.heappush(self.heap, (job.get_remaining_time(), job.version, job))

        print("Agendador iniciado")
        await self.loop()

    async def update_interval(self, command_name: str, new_value: list[int]) -> int:
        """ Atualiza o intervalo de um comando e retorna o tempo restante para rodar em segundos """
        for job in self.jobs:

            if job.update_interval(command_name, new_value):    # se atualizou é porque achou o comando
                heapq.heappush(
                    self.heap, (job.get_remaining_time(), job.version, job)
                )
                self.wakeup.set()
                return int(max(0, job.get_remaining_time() - monotonic()))
            
        # trocar por um erro interno depois
        raise RuntimeError("Command not found")