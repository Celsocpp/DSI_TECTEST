1. ¿Qué pasó? Línea de tiempo con horas. Ojo con las zonas horarias de los anexos.
2. ¿Cuál es la causa raíz? Una sola. Di por qué lo demás que ves es consecuencia y no causa.
3. ¿Qué hallazgos son el mismo incidente y cuáles independientes? Agrupa y justifica.
4. ¿Qué parece un problema y no lo es, y qué no lo parece y sí lo es?
5. ¿Cómo lo comprobaste? Para la causa raíz y para al menos otro hallazgo, di qué hipótesis tenías, cómo la pusiste a prueba con los datos o con tu código, y qué salió. Una conclusión comprobada vale más que una afirmada.


1.1. Finalizo el proceso del bot debido a no poder conectarse a la base de datos desde 02:31:15 UTC hasta 03:02:50 UTC lo cual se ha repetido en los ultimos 3 dias.
1.2. 3200 facturas con NIT del prestador no coincide con el registrado ante la EPS del mismo cliente sucediendo desde hace 4 dias.
1.3. Informes internos con Plantilla 'resumen_v2' no encontrada del 14, 16 y 17 de octubre. 
4.4. El bot consume la ram suficiente como para agotarla y termina cauzando que el bot mate el proceso.

2.El bot estaba consumiendo la ram a medida que cargaba las facturas pendientes de radicacion, lo cual causo que el kernel matara el bot a las 02:31:14 UTC, es posible que tenga que ver por la cantidad de facturas cargadas, algun cambio en el codigo del bot en los ultimos 3 dias que haga que no suceda algun tipo de liberacion de memoria o la carga desde el dia 16 de las facturas con el problema de NIT, posiblemente la el fallo de la coneccion venga de la saturacion de los procesos en el servidor lo cual hace que pierda respuestas de la base de datos si es que la base de datos fue degradada o incluso tambien fue cerrado su proceso (faltaria ver el log historial de la base de datos, o si sigue activa de sus conecciones o si el proceso de otros bots fue finalizado o si la base de datos esta en un servidor distinto ver la conecsiones de este o si las conecciones con el bot fueron bloqueadas de alguna manera).

3.1. 3200 facturas con NIT del prestador no coincide con el registrado ante la EPS es indenpendiente a la falla del bot con la coneccion de la base de datos o el gasto de memoria a menos que se sigan cargando al no poderce procesar entonces seria dependiente o incluso la causa inicial con la ram (pero si esta estipulado el no procesar la factura si esto sucede) pero lo descarto debido a la antiguedad y cantidad ya que el bot tiene en la cola de procesos un lote de 1842 facturas para el dia 17 de octubre y 3200>1842, por tanto es independiente NOTA: si son descartadas y no se procesan dependiendo de cuando hagan la validacion y no las carga de lo contrario podria ser candidato a posible causa de la saturacion de la ram si lleva cargandolas desde 4 dias atras y ya para el terce dia empieza verce afectado el consumo de la ram.
3.2.Los informes internos son independientes por la antiguedad y poca relacion del problema del bot.
3.3.Que el bot no tenga forma de conectarse a la base de datos y consuma todos los intentos de reinicio dedusco que es una concecuencia del fallo con el consumo de la ram debido la falta respuesta de la base de datos. 

4.1. Parece un problema que el bot no pueda conectarse a la base de datos, pero es una consecuencia de la saturacion de la ram.
4.2. Las 3200 facturas con el problema del nit no parece un problema pero puede ser causado por alguna entrada del nit por la cantidad de facturas con el mismo problema, mas que un porblema de las facturas en si pero al ser facturas sigue teniendo problemas de dinero si no se soluciona.

5.Prodria comprobarse si se tiene acceso a lo que se menciona en la nota del punto 3.1 o los logs de la base de datos o el estado del(os) servidor(es), las conecciones de la base de datos, los logs de los otros bots.

Posibles hipotesis.
1. Si la validacion del nit de las 3200 sucede despues de cargar las facturas entonces estas facturas no estan siendo procesadas, lo cual puede que desde el dia 16 no empiece a saturar la ram pero ya empiezan a estar cargadas y para el dia 17 ya hay las suficientes como para que con las nuevas que se van cargando empiecen utilizar demasiado la ram hasta que el kernel mata el proceso sucede lo demas con la coneccion de la base de datos.

2. Pocible fallo con la liberacion de memoria en el codico por algun cambio reciente si el bot ya tiene tiempo y hasta ahora presenta el fallo o el bot es nuevo con y presenta este fallo.
