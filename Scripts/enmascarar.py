import re


def enmascarar(mensaje):
    patrones = [

        (r'(?i)(paciente_id=)(\S+)'),
        (r'(?i)(nombre=")([^"]*)(")'),
        (r'(?i)(dx=)(.*?)(?=\s+\w+=|$)'),
        (r'(?i)(valor=)(\S+)'),
    ]


    for patron in patrones:
        mensaje = re.sub(
            patron,
            lambda m: '*' * len(m.group()),
            mensaje
        )

    return mensaje
