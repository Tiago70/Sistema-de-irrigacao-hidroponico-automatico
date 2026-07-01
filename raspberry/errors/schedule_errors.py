from .rasp_error import RaspInternalError

class JobNotFoundError(RaspInternalError):
    """Erro para quando um job não for encontrado no agendador"""
    code = "JOB_NOT_FOUND"
    
    def __init__(self, job_name: str):
        message = f"Job not found: {job_name}"
        super().__init__(message)


class CommandNotFoundError(RaspInternalError):
    """Erro para quando um comando não for encontrado em um trabalho"""
    code = "SCHEDULER_COMMAND_NOT_FOUND"

    def __init__(self, command_name: str, job_name: str):
        message = f"Command not found: {command_name} for job {job_name}"
        super().__init__(message)