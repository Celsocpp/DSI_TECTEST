1. Tabla con prioridad P1/P2/P3 por hallazgo, justificación y orden de atención. Usa el nivel de servicio contratado (Anexo C, parte 5).
2. Plan de las primeras dos horas: qué revisas, en qué orden, cuándo escalas y a quién.
3. Qué NO vas a hacer, y por qué. Vale tanto como lo anterior.
4. La llamada que nadie contesta. Al final, en pocas líneas:

   Son las 3 de la mañana. El bot Elite sigue caído, el workaround del runbook no lo resuelve, y ya escalaste al desarrollador, al líder técnico y a la dirección de operaciones. Llevas 40 minutos sin que nadie conteste. El cierre de facturación del cliente es en dos días.

   ¿Qué haces? Di qué harías, qué no harías bajo ninguna circunstancia, y qué dejarías registrado.

No hay una única respuesta correcta. Nos interesa dónde pones tú el límite.

1.
  P1 
  Resolver la situacion con bot_radicacion_eps, es nivel Elite y esta caido, lo cual repercute en cartera y verificar que no este caido nada mas y los estados del(os) servidor(er) y ver si la validacion del NIT no influyo en el consumo de ram del bot. 
  
  P2
  Ver que sucede con las facturas con problema con el NIT en caso de que no haya afectado al bot pues es nivel Critical y al ser facturas sigue teniendo problemas de cartera aunque no a la misma escala que la anterior.
  
  P3
  Ver que pasa con la falta de informes internos. Es nivel standar, es independiente y no afecta cartera. 

2. Analizar por que el bot no se conecta a la base de datos para que siga operando mientras se resuelve la situacion ver si la base de datos sigue operando o si el servidor tiene aun un alto consumo realentizando todos los procesos, si no es posible, investigar la causa de la caida del bot ver si las 3200 facturas tienen algo que ver pues siguen siendo un numero muy alto y da sospechas mientras que si es posible visualiar el codigo ver como carga las facturas el bot si es que todo bien de una cantidad de facturas cargadas sin procesar o falta de liberacion de memoria, correlacionar las hipotesis para ir eliminando hipotesis de las posibles sospechas una a una.

Si se necesita reiniciar algo escalar a coordinacion con la Direccion de Operaciones de Producto lo mas pronto posible para poder recuperar la operabilidad.
Si hay un problema del codigo escalar al RPA Developer con un ticket contando lo que he encontrado lo mas rapido posible para que no suceda algo similar de nuevo ya que el bot seguira operando o mientras se trata de recuperar su operabilidad. 

3. No reiciar nada para esperar que todo vuelva funcionar mientras paso tikets a lo loco. Puede perjudicar a otros procesos y dificultar la investigacion.

4. Confirmar que no es solo panico y tratar de realizar la escabilidad mientra hago lo que este a mi alcance, si no buscar un forma alternativa si es que tengo informacion al respecto si no buscarla dentro lo que este al alcance para tratar de recuperar algo de la operabilidad y estar persistente con la escabilidad.
