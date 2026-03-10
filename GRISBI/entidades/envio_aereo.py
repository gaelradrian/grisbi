from entidades.envio import Envio

class EnvioAereo(Envio):
    
    def __init__(self, cliente: str, direccion: str, peso: float, distancia: float, tarifa_aereopuerto: float, impuesto_envio_aereo: float ):
        super().__init__(cliente, direccion, peso, distancia)
        self.tarifa_aereopuerto = tarifa_aereopuerto
        self.impuesto_envio_aereo = impuesto_envio_aereo
        
        
    def calcular_costo_aereo(self) -> float:
           costo_base = self.calcular_costo_base()
           total = (self.tarifa_aereopuerto * self.impuesto_envio_aereo) + costo_base 
           return total
        
        
        
    