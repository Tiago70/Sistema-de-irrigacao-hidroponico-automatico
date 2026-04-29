"""
Código responsável por agrupar todos os sensores em um só lugar,
facilitando a utilização dos mesmos
"""

from sensors.conductivity import Conductivity
from sensors.temperature import Temperature
from sensors.water_pump import WaterPump

# para ficar mais simples, coloquei a tranformação dos dados
# aqui mesmo
from schemas.serial_response import SerialResponse
from mqtt_con.schemas.responses import Response, ErrorDetail

class SensorManager():
    def __init__(
            self,
            temperature: Temperature, 
            conductivity: Conductivity, 
            water_pump: WaterPump
        ) -> None:
        self.temperature = temperature
        self.conductivity = conductivity
        self.water_pump = water_pump

    # aqui é apenas uma conversão básica e sem tipagem, futuramente
    # isso deve ser colocado em um módulo dedicado com tipagem
    def convert(self, response: SerialResponse) -> Response:
        if not response.success and response.error:
            return Response(
                success=False,
                error=ErrorDetail(code=response.error.error_type, message=response.error.message)
            )
        
        response.payload = response.payload or "OK"
        
        return Response(
            success=True,
            body={"message":response.payload}
        )
    
    async def get_value(self, sensor_code: str) -> Response:
        # fiz esse método para facilitar pegar um valor a partir de
        # um código do sensor, possivel melhoria aqui
        if self.temperature.sensor_code == sensor_code:
            return self.convert(await self.temperature.read())
        
        if self.conductivity.sensor_code == sensor_code:
            return self.convert(await self.conductivity.read())
        
        if self.water_pump.sensor_code == sensor_code:
            return self.convert(await self.water_pump.read())
        
        return Response(success=False, body={"message": "Sensor code not found"})