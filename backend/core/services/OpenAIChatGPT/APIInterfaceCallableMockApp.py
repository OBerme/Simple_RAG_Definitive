import os
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

OPEN_AI_KEY = os.getenv('OPEN_AI_KEY')
OPEN_AI_MODEL = os.getenv('OPEN_AI_MODEL')
client = OpenAI(api_key=OPEN_AI_KEY)

# Configuración del modelo de OpenAI
# Puedes elegir un modelo rápido y eficiente como GPT-3.5 o un modelo más potente como GPT-4
DEBUG_MODE=True
# O puedes usar: 'gpt-4o' (Omni) o 'gpt-4-turbo'

# La clave API se cargará automáticamente de la variable de entorno OPENAI_API_KEY
# (Asegúrate de configurar esta variable en tu .env o Docker Compose)

CHANGE_PROMPT = False

PROMPT_EXAMPLE_1 = """
## Desde a3responde puedes hacer el seguimiento de tus casos

Para hacer un **correcto seguimiento de tus casos** y ver todas las
interacciones que has tenido, puedes accedes a “**Casos** ” de **a3responde**.

En el apartado "**Todos los casos** " puedes ver la relación de tus casos, tanto
los abiertos, como los cerrados, con toda la información relativa al caso
(número de caso, fecha de creación, si está abierto o cerrado, etc.):

**Si has creado un caso** , este queda registrado en “**Casos abiertos** ”.
Puedes acceder a él pulsando sobre el número del caso.

En el campo "**Origen del caso** " puedes ver si el caso se ha creado desde
a3responde o desde el asistente virtual. En el siguiente ejemplo, podemos ver
que el caso se ha dado de alta desde el asistente virtual y, por tanto, se
visualiza la descripción "**ChatBot** ":

**Importante:** Si la respuesta ofrecida no ha resuelto tu consulta, o no has
recibido noticias del equipo de Soporte, **no es necesario crear un nuevo
caso**. Puedes continuar la comunicación con nosotros desde el **caso original
en a3responde** o desde el **email de seguimiento** que recibiste, siempre que
el caso esté dentro del plazo establecido.

Para hacerlo, simplemente escribe tu comentario en el campo correspondiente y
pulsa **"Agregar comentario"**.

###  ¿Cuándo puedes responder a un caso?

Los casos pueden encontrarse en varios estados, pero lo más importante es saber
**cuándo puedes seguir escribiendo en el mismo caso** y **cuándo debes crear uno
nuevo** :


  * **Nuevo:** El caso se ha creado y puedes añadir comentarios o anotaciones. Este es el **momento ideal para aportar toda la información relevante** desde el inicio.
  * **En proceso:** El caso ya está siendo gestionado por un agente. **Puedes seguir escribiendo en el mismo caso si necesitas añadir información** adicional o hacer comentarios.
  * **Resuelto** : Aunque el caso se haya dado por finalizado, **puedes seguir respondiendo**. Si añades un comentario, el caso se **reabrirá automáticamente**.
  * **Cerrado** : El caso ya no admite respuestas. En este supuesto, deberás **crear un nuevo caso**. Para facilitar la gestión, te recomendamos **mencionar el número del caso anterior**.
--- FIN DOCUMENTO: a3responde.wolterskluwer.com_es_s_article_Seguimiento-de-tus-casos ---

--- LINK: https://a3responde.wolterskluwer.com/es/s/article/guia-empleados-hogar ---


Enviando solicitud al modelo gpt-5-nano...
Contenido:  Para generar un Excel con los datos de tus empleados, tienes varias opciones según lo que necesites exportar y la versión de tu sistema. En general, la mejor ruta es exportar directamente desde el área de nómina o, si necesitas un listado más específico para ERTE/ERE, crear un formato personalizado y exportarlo a Excel. A continuación te doy las vías más habituales y sus pasos prácticos.      

Primero, la exportación directa de datos personales y económicos a Excel
- Verifica si tu sistema tiene disponible la función de exportación en la versión que usas. Esta funcionalidad está descrita como disponible en la versión PLUS; si no la tienes, podrías necesitar un ajuste de versión o una alternativa de listado.
- Accede a Gestión / Generador de informes / Datos Personales/Económicos.
- Elige las empresas de las que quieres exportar. En “Datos a Exportar” podrás configurar qué tipo de paga exportar (por ejemplo: Mensual, Finiquito, Extra, Atrasos, Anticipo, etc.) y el periodo de la paga que te interesa.
- Ten en cuenta que solo se exportarán los trabajadores que tengan pagas calculadas en ese periodo; si necesitas incluir a todos, ajusta el periodo o la configuración de las pagas.
- Campos Disponibles: selecciona los datos personales que quieres incluir en el archivo Excel (tipo de documento, DNI, Centro de Trabajo, Apellidos y Nombre, etc.). Por defecto suelen estar todos marcados; desmarca los que no necesites y marca los que sí.
- Opciones de selección: puedes usar la opción Marcar/Desmarcar todos para agilizar la selección de campos.
- Genera el archivo: pulsa Listar o Enviar a Excel. Se abrirá automáticamente un archivo de Excel con los datos personales combinados con los importes calculados de las pagas en el periodo indicado.
- Consejos y consideraciones: al exportar, revisa que la selección de Campos Disponibles cubra los datos que necesitas (por ejemplo, identificar a cada empleado por DNI, nombre completo, centro de trabajo y las columnas de los importes). Si necesitas un desglose por centros de trabajo, puedes utilizar opciones de exportación que agrupen o creen hojas separadas, dependiendo de la configuración de tu entorno.

Listados orientados a ERTE/ERE para obtener datos de los trabajadores
- Si lo que buscas es un listado específico para la tramitación de ERTE/ERE, puedes crear un informe con datos de trabajadores en ERTE. 
- Ve a Listados / Documentos de gestión / Resumen de nómina.
- Abre la sección de formato y crea uno nuevo: describe el formato y añade los campos que necesites. En tu ejemplo, se pueden incluir NIF, NASS, Fecha de alta, Código de contrato, Fecha de inicio y fin de contrato, Código de categoría, Descripción de categoría, CNO (código de ocupación), Provincia, Importe bruto, y el importe de salario por concepto (configuración de empresa y concepto salarial).
- Ordena los campos y guarda el formato. Luego genera el listado utilizando ese formato y pulsa Listar o Enviar a Excel. El resultado será un archivo de Excel que contiene los datos solicitados y, si configuras el desglose por Centros de Trabajo, obtendrás una hoja por centro.
- Este método es particularmente útil cuando necesitas registrar datos personales del trabajador junto con las retribuciones y otros conceptos de nómina para un periodo anual o específico, y ofrece flexibilidad para ajustar qué campos llevar al Excel.

Guía para Empleados del Hogar (opciones de exportación y listados)
- Si trabajas con el Régimen de Empleados del Hogar, también existen rutas para generar nómina y listados de costes. Aunque el procedimiento varía, puedes crear listados de costes y la nómina desde la propia interfaz de Hogar. Esto incluye aspectos como la base de cotización por tramos y la gestión de retenciones, además de la posibilidad de generar listados que ayuden a cuadrar el coste real para el empleador.
- En este régimen, se recomienda seguir las rutas específicas de ese módulo para obtener la exportación de datos y los listados de costes, y considerar la obtención de recibos de salario y la generación de informes de costes para la contabilidad del hogar.
- Si te interesa este caso particular, puedo darte pasos adaptados al flujo exacto que usos en Hogar y ayudarte a preparar un Excel con las columnas que necesitas (por ejemplo, datos del trabajador, centro de trabajo, categorías, y los importes de nómina correspondientes).

Consejos prácticos para adaptar la exportación a tus necesidades
- Define con claridad qué datos quieres en el Excel: identificación del empleado (DNI/NIF), datos de contacto o centro de trabajo, datos de la nómina (importes de paga), y cualquier campo adicional como sexo, puesto, categoría, o código de contrato.
- Decide si quieres un único archivo con todas las columnas o varias hojas: por ejemplo, una hoja con datos personales y otra con importes de paga, o una hoja por centro de trabajo si la opción de desglose por Centro de Trabajo está disponible.
- Si trabajas con ERTE/ERE, la opción de formato personalizado te facilita adaptar exactamente qué campos se exportan y en qué orden. Esto ayuda a que el Excel tenga una estructura lista para presentar a la gerencia o a la autoridad competente.
- Recuerda que, si necesitas información adicional que el sistema no muestre por defecto, puedes ampliar los Campos Disponibles incluyendo campos de seguridad social, código de contrato, información de nómina y otros conceptos salariales, siempre respetando la configuración y permisos de tu sistema.

Si me dices cuánta información quieres exactamente en el Excel (solo nómina, o también datos personales y centro de trabajo; y si necesitas un único archivo o varias hojas), te propongo un conjunto de pasos ya adaptados a tu versión y a tu flujo de trabajo para que puedas generar el Excel en una sola operación.

---------------

Exportar nómina y datos para Excel
@@@@@@@@@@@@@@@
https://a3responde.wolterskluwer.com/es/s/article/exportar-datos-personales-y-economicos-a-excel, https://a3responde.wolterskluwer.com/es/s/article/listado-con-datos-de-trabajadores-para-tramitar-los-ere-y-erte, https://a3responde.wolterskluwer.com/es/s/article/guia-empleados-hogar
"""

PROMPT_EXAMPLE_2 = """
    Para configurar los mínimos de stock de forma efectiva conviene distinguir entre dos conceptos clave: el stock mínimo y el punto de pedido (ROP, por sus siglas en inglés). El stock mínimo es la reserva mínima que quieres mantener en almacén para hacer frente a variaciones de demanda o imprevistos sin quedarte sin inventorios, mientras que el punto de pedido es la cantidad de existencias que, al alcanzarse, activa una reposición para evitar quedarse sin stock antes de recibir el pedido. En la práctica, se suelen vincular ambos conceptos a una política de reabastecimiento que persiga un nivel de servicio deseado y unas condiciones de coste razonables.

    Pasos prácticos para configurarlos

    1) Define el objetivo de servicio por artículo
    No todos los productos requieren el mismo nivel de servicio. Clasifica tu catálogo (por ejemplo, A, B y C) y asigna objetivos de servicio distintos. Los artículos de mayor valor o con mayor rotación—los de clase A—tienden a requerir niveles de servicio superiores y, por tanto, mayores stock mínimos y puntos de pedido más conservadores.

    2) Reúne y limpia los datos
    Necesitas datos históricos de demanda por artículo (diaria o semanal), el plazo de entrega del proveedor (lead time) y la variabilidad de la demanda. También importa conocer las fechas de entrega reales, la fiabilidad de tus proveedores y, si aplica, estacionalidad. Registra también el stock actual, costes de pedido y costes de mantenimiento de inventario.

    3) Calcula la demanda durante el lead time
    Demanda durante el lead time (DLT) = demanda diaria promedio x lead time (en días). Si tu lead time es en días hábiles, úsalo así; si es en días naturales, ajusta el cálculo. 

    4) Evalúa la variabilidad y calcula el stock de seguridad
    - Desviación típica de la demanda diaria (σD) durante el periodo considerado.
    - Lead time en días (L).
    - σDL = σD x sqrt(L) (demanda durante el lead time).
    - Elige un nivel de servicio deseado (por ejemplo, 95% o 99%). El valor z correspondiente se obtiene de la tabla normal (aproximadamente 1.65 para 95%, 2.33 para 99%).        
    - Stock de seguridad (SS) = z x σDL.

    5) Determina el punto de pedido (ROP)
    - Demanda durante el lead time (DLT) = promedio diario x lead time.
    - ROP = DLT + SS.
    Cuando el inventario disponible alcance el ROP, ejecuta la reposición para volver a alcanzar un nivel de stock seguro.

    6) Define el stock mínimo
    - Opción conservadora: igual al SS (mantenes una reserva puramente de seguridad).
    - Opción operativa: establece un mínimo que cubra parte de la demanda durante un periodo de revisión adicional (por ejemplo, 1–2 semanas) para compensar posibles retrasos o variaciones.
    - Si tu revisión de inventario es periódica, puede ser razonable fijar el stock mínimo como SS más una cobertura adicional para el periodo entre revisiones.

    7) Configuración en el sistema
    - Campo de stock mínimo: fija el mínimo deseado por artículo.
    - Punto de pedido: introduce el valor ROP calculado.
    - Cantidad a pedir: define la cantidad de pedido (EOQ o una cantidad acordada con proveedores) que repondrá desde el nivel actual hasta el máximo deseado.
    - Máximo de stock: establece un tope para evitar sobreacumulación.
    - Política de revisión: selecciona si es una revisión continua (ERP dispara pedido al alcanzar ROP) o si es una revisión periódica (revisa a intervalos fijos y reordena para regresar al nivel máximo).

    8) Mecanismos de revisión y ajuste
    - Monitoriza regularmente (semanal o quincenal) los artículos con mayor rotación y mayor variabilidad.
    - Ajusta SS y ROP ante cambios en lead times, confiabilidad de proveedores o cambios de demanda estacional.
    - Si trabajas con productos perecibles o con caducidad, añade consideraciones de obsolescencia y rotación en tus cálculos.

    9) Ejemplos operativos
    Ejemplo simplificado: artículo X
    - Demanda diaria promedio: 25 unidades
    - Lead time: 10 días
    - σD: 8 unidades
    - Nivel de servicio: 95% (z ≈ 1.65)
    - σDL = σD x sqrt(L) ≈ 8 x sqrt(10) ≈ 25.3
    - SS ≈ 1.65 x 25.3 ≈ 41–42 unidades
    - DLT ≈ 25 x 10 = 250 unidades
    - ROP ≈ 250 + 42 ≈ 292 unidades
    - Stock mínimo recomendado: 292–300 unidades (dependiendo de si quieres incluir una cobertura adicional)
    - Cantidad a pedir: si tu política es EOQ, calcula la cantidad óptima y ajústala para no superar el stock máximo.

    10) Seguimiento y mejora continua
    - Revisa métricas como tasas de stockouts, rotación de inventario y coste total de inventario.
    - Ajusta SS y ROP cuando cambien las condiciones de suministro o la demanda.
    - Implementa alertas automáticas para cuando el inventario caiga por debajo del stock mínimo o esté por debajo del ROP.

    Qué documentos serían útiles para afinar la configuración
    - Datos de demanda histórica por artículo (últimos 12–24 meses) y su variabilidad.
    - Lead times y fiabilidad de cada proveedor.
    - Políticas de servicio por categoría de producto.
    - Costes de pedido y costes de mantenimiento de inventario.
    - Niveles de stock actuales y estructuras de lote/embalaje.
    - Cualquier regla de negocio especial (caducidad, lotes, restricciones de compra).

    Si quieres, te puedo ayudar a crear una plantilla de cálculo en tu hoja de cálculo o a orientar la configuración en tu ERP con ejemplos adaptados a tu catálogo.

    ---------------

    Punto de pedido
    @@@@@@@@@@@@@@@
    https://a3responde.wolterskluwer.com/es/s/article/como-crear-un-trabajador-autonomo, https://a3responde.wolterskluwer.com/es/s/article/como-hacer-una-afiliacion-de-un-trabajador-por-sistema-red, https://a3responde.wolterskluwer.com/es/s/article/190-gastos-de-seguridad-social-se-duplican-en-a01-a02, https://a3responde.wolterskluwer.com/es/s/article/afiliaciones-como-generar-el-movimiento-ma-alta-de-los-trabajadores
    """
def obtener_contenidos_y_combinar(lista_archivos_contenidos_matrix):
    """
    Combina el contenido de los archivos en un solo string, limitando a los primeros 5.
    (La lógica es idéntica a la versión de Gemini).
    """
    
    # max_list_matrix_files = 
    contenido_total = ""
    for next_contenido_fichero in lista_archivos_contenidos_matrix:
        nombre_archivo = next_contenido_fichero[0]
        try:
            # Encapsulamos cada documento para que el modelo sepa dónde empieza y termina
            contenido_total += f"--- INICIO DOCUMENTO: {nombre_archivo} ---\n"
            contenido_total += next_contenido_fichero[1] + "\n"
            contenido_total += f"--- FIN DOCUMENTO: {nombre_archivo} ---\n\n"
        except Exception:
            # En este contexto, si el contenido ya está en la matriz, esto rara vez se usa
            print(f"Advertencia: Error al procesar el contenido de: {nombre_archivo}")
    return contenido_total

async def evaluar_documentos(contenido_combinado: str, query: str, instruccion_sistema: str):
    """
    Llama a la API de OpenAI para evaluar los documentos y generar la respuesta.
    """
    global CHANGE_PROMPT
    prompt = ""
    if CHANGE_PROMPT :
        prompt = PROMPT_EXAMPLE_1
    else: 
        prompt = PROMPT_EXAMPLE_2
        
    CHANGE_PROMPT = not CHANGE_PROMPT
    return prompt

# Función de enrutamiento que utiliza la lógica combinada
#Pre: list_matrix_files:should be a matrix with the name and the content of the file, like this way:
#           [name_file, content_file]
# query: should be query of the user
# instruccion_sistema: should be the instructions for the AI that it should keep in mind.
#Post: it will return an string with the response of the AI, or an string with the iternal error.
async def getResponseUsingFiles(list_matrix_files, query, instruccion_sistema, links):
    contenido_para_gemini = obtener_contenidos_y_combinar(list_matrix_files)
    
    if contenido_para_gemini.strip():
        # Llamamos a la función asíncrona y la esperamos (await)
        return await evaluar_documentos(contenido_para_gemini, query, instruccion_sistema)
    else:
        print("No se encontró contenido en los archivos para enviar.")
        return "No se proporcionó contenido para evaluar."