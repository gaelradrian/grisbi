from entidades.envio_terrestre import EnvioTerrestre
from entidades.envio_aereo import EnvioAereo

et = EnvioTerrestre("Juanito hernandez",
                    "calle 10 colonia centro, Guaymas Sonora",
                    12.5,
                    1393,
                    1450)
ea = EnvioAereo("juan volador",
                "las colinas, Guaymas Sonora",
                50.65,
                1565.65,
                4646,
                14.2)

total = et.calcular_costo()
print (total)

total_envio_aereo = ea.calcular_costo_aereo()
print(total_envio_aereo)