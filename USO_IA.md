Prompt desde Mejora de taller 3, para inicializar el taller 4.
prompt 1(uso IA:  COPILOT WEB MICROSOFT):
Necesito que se genere codigos únicos para cada pedido y evitar registros duplicados.
Indicación:
incorporar la generación automática del código con uuid4 al guardar el Pedido.

Solución:
en código único dentro de save() solo si el pedido aún no tiene codigo (por ejemplo, if not self.codigo: self.codigo = f"PED-{uuid.uuid4().hex[:8].upper()}") ademas, importe uuid al inicio del código en models.py.

prompt 2(uso IA:  COPILOT WEB MICROSOFT):
UnboundLocalError at admin/catalogo/pedido/ por que pasa ese error?
Indicación:
Ese error ocurre en catalogo\models.py dentro de total. porque Python trata base como variable local de toda la función cuando en alguna rama del if se le asigna un valor (base = ...) sin haberla inicializado antes en todas las rutas posibles.
Por qué pasa esto
Si base se asigna solo dentro de una condición (por ejemplo if self.precio_unitario is not None: base = self.precio_unitario) y esa condición no se cumple, al intentar leer base más abajo Python lanza UnboundLocalError: cannot access local variable 'base' where it is not associated with a value
Solución:
Debia agregar base = self.pedido_unitario en el models.py en la definicion de pedido para el total del pedido asi base queda con un valor y se evita el UnboundLocalError.

prompt 3(uso IA:  COPILOT WEB MICROSOFT, COPILOT GITHUB):
necesito que en admin en la sección de pedidos se agregue la columna de precio_unitario.
respuesta IA:
crear un método personalizado dentro de la clase PedidoAdmin, decorado con @admin.display(description='Precio Unitario'), que obtuviera el precio unitario del pedido (o el precio del juego como respaldo) y lo pasara por la función de formato en pesos chilenos (formato_clp), agregando luego el nombre de ese método a la tupla list_display.
Solución:
añadi la columna precio_unitario en PedidoAdmin dentro de admin.py. luego se muestra en el admin del servidor local en la sección de pedidos se muestran en la tabla el precio unitario que muestra el precio del juego de mesa formateado en pesos Chilenos.

prompt 4 (uso IA: COPILOT WEB MICROSOFT, COPILOT GITHUB):
Necesito que se muestre la fecha y hora que se realiza el pedido en el comprobante (pedido_exitoso.html).
respuesta IA:
indicó agregar una nueva fila dentro del contenedor de datos del comprobante en pedido_exitoso.html para renderizar pedido.fecha_pedido aplicando el filtro date de plantillas de Django {{ pedido.fecha_pedido|date:"d/m/Y H:i" }} Y muestra el código del pedido, el juego, la cantidad y el total formateado en CLP.
solución:
en confirmación de datos en pedido_exitoso.html agregue <p><strong>Fecha y hora</strong><span>{{ pedido.fecha_pedido | date:"d/m/Y H:i" }}</span></p>

prompt 5 (uso IA: COPILOT WEB MICROSOFT, COPILOT GITHUB):
cuando hago un pedido y refresco la pagina el pedido vuelve a registrarse pero con diferente código.
respuesta IA:
me explicó que renderizar directamente pedido_exitoso.html como respuesta a una petición POST deja al navegador en la URL del formulario (/juego/<juego_id>/pedido/), cuando refresco reenvía el POST, crea otro pedido y vuelve a descontar stock. Para evitar esto, me indicó aplicar el patrón Post/Redirect/Get: cuando guarde el Pedido y descuente el stock dentro de transaction.atomic() con select_for_update(), devolver redirect('pedido_exitoso', codigo=pedido.codigo) hacia una vista GET dedicada a mostrar el comprobante según su código.

Solución:
en views.py implementa la redirección hacia pedido_exitoso con su ruta en urls.py e hice pruebas para ver que no se esta duplicando el registro del pedido.

