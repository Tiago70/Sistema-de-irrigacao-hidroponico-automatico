from services.events_service import EventsService
from .schemas import NotificationMessage, DataMessage, WarningMessage, ErrorMessage

class EventProcessor:
    def __init__(self, events_service: EventsService):
        self.events_service = events_service

    def _process_error(self, error: ErrorMessage):
        print('erro recebido', error)

    def _process_warning(self, warning: WarningMessage):
        print('aviso recebido', warning)

    def _process_data_message(self, measurement: DataMessage):
        print('medição recebida:', measurement)
        self.events_service.add_measurement(
            device_id=measurement.device_id,
            value=measurement.current_value,
            sensor_name=measurement.sensor_name,
            dt=measurement.created_at
        )

    async def process_event(self, event: NotificationMessage):
        if isinstance(event, DataMessage):
            self._process_data_message(event)

        elif isinstance(event, WarningMessage):
            self._process_warning(event)

        elif isinstance(event, ErrorMessage):
            self._process_error(event)