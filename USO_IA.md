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

Prompts TALLER FINAL:
Prompt 1 (USO IA COPILOT MICROSOFT/IN-LINE SUGGESTIONS COPILOT GITHUB):
Si creo el serializer.py como serializo los modelos de models.py
Resultado:
Crear el archivo serializers.py dentro de la app del proyecto (catalogo o el nombre que tenga tu app).
Importar serializers desde rest_framework y los modelos Categoria, Juego y Pedido desde .models.
Definir tres clases que hereden de serializers.ModelSerializer —CategoriaSerializer, JuegoSerializer y PedidoSerializer— configurando cada Meta con model apuntando a su modelo respectivo y fields = '__all__' como base inicial.
Solución:
creo el serializer.py en catalogo y importo el serializer y los modelos. además, se definen las clases para los 3 modelos (pedidos, categorias y juego), configurados con META y su modelo y los fields quedan en ALL para iniciar.

Prompt 2  (USO IA COPILOT MICROSOFT/IN-LINE SUGGESTIONS COPILOT GITHUB):
necesito crear la API en views.py que necesito para conectar los serializer con sus modelos
resultado IA:
Importar viewsets desde rest_framework, los modelos Categoria, Juego y Pedido desde .models, y CategoriaSerializer, JuegoSerializer y PedidoSerializer desde .serializers.
Definir CategoriaViewSet, JuegoViewSet y PedidoViewSet heredando de viewsets.ModelViewSet, asignando en cada uno su queryset inicial (objects.all()) y su serializer_class.
Solución:
se define los viewsets para cada clase, con un queryset que trae todos los datos serializaer class que trae su clase serializada.

Prompt 3 (USO IA COPILOT MICROSOFT/IN-LINE SUGGESTIONS COPILOT GITHUB):
como creo las rutas de la API
resultado IA:
propone configurar las rutas de la API en urls.py siguiendo estos pasos:
Importar path e include desde django.urls y DefaultRouter desde rest_framework.routers.
Importar CategoriaViewSet, JuegoViewSet y PedidoViewSet desde .views.
Crear una instancia router = DefaultRouter() y registrar cada recurso con router.register(...): categorias (CategoriaViewSet), juegos (JuegoViewSet) y pedidos (PedidoViewSet).
solución:
Conecte las rutas las rutas de la API con DefaultRouter bajo la api/categorias, juegos y pedidos manteniendo las rutas de la 3ra sumativa

Prompt 4 (USO IA COPILOT MICROSOFT/IN-LINE SUGGESTIONS COPILOT GITHUB):
como creo las cuentas de usuario en el sitio  donde cualquier persona que ingrese al sitio cree su cuenta con su nombre de usuario, correo y contraseña que se escriba 2 veces para poder y las 2 veces debe coincidir para validar. correo obligatorio y no se puede repetir el correo entre distintas cuentas. con la cuenta creada se debe poder iniciar sesión y cerrar sesión.  el menu de la plantilla base muestra el nombre de la persona la opción de salir cuando hay sesión y las opciones de entrar y registrarse cuando no la hay. el catalogo y el detalle de los juegos se siguen viendo sin iniciar sesión pero para hacer la compra se debe requerir sesión iniciada.

resultado IA:
La IA me indicó agregar un formulario de registro de usuarios en el archivo forms.py mediante una clase RegistroForm basada en ModelForm. También me indicó implementar validaciones para que el correo electrónico fuera obligatorio, verificar que no existieran correos repetidos entre usuarios y comprobar que las dos contraseñas ingresadas coincidieran antes de permitir el registro. Además, me explicó cómo integrar este formulario posteriormente con las vistas de registro, inicio de sesión y cierre de sesión de Django para cumplir los requisitos del Taller Final.

solución:
cree un formulario de registro en forms.py clases para validar correo y contraseña (contraseñas 2 veces para confirmar su validación que sea la misma) y el correo que no se repita y que se complete su campo que no se deje vacío.

uso de inline suggetions: para agregar al formulario de registro el nombre y apellido en fields de registroForm.

Prompt 5 (USO IA COPILOT MICROSOFT/IN-LINE SUGGESTIONS COPILOT GITHUB):
como registro la vista del formulario de registro de usuario:
la IA me indico que en views.py añadir from django.contrib.auth.models import User (trae el modelo de usuario de django), from django.contrib.auth import login (trae la función de login de django), from .forms import RegistroForm (para traer el registroForm del forms.py) 
resultado IA:
La IA me indicó crear un formulario de registro llamado RegistroForm en el archivo forms.py utilizando ModelForm y el modelo User de Django. También me indicó agregar los campos username, first_name, last_name, email, password y password_confirm, además de implementar validaciones para verificar que el correo electrónico fuera obligatorio, que no existiera otro usuario registrado con el mismo correo y que la contraseña coincidiera con su confirmación
solución:
importe el from django.contrib.auth.models import User /para traer el modelo de user de django/, from django.contrib.auth import login /para traer función de login/. e importe el from .forms import RegistroForm /para traer el RegistroForm del forms.py/ y defino registro el cual recibe los datos ingresados en el formulario, la función revisa si el metodo es POST revisa que las validaciones sean validas y xon form.save guarda el objeto usuario temporalmente. con set_password guarda la contraseña de forma cifrada guarda el usuario con user.save(). inicio sesión automaticamente con login (request, user) y redirecciona al inicio con return redirect('inicio'). en caso de que, el usuario ingresa por primera vez le muestra el formulario de registro. 

Prompt 6 (USO IA COPILOT MICROSOFT/IN-LINE SUGGESTIONS COPILOT GITHUB):
como accedo a las rutas de login y logout para acceder al formulario de registro de usuario.
respuesta IA:
La ia me indicó que en urls.py debia importar el from django.contrib.auth import views as auth_views /que importa las vistas de importa las vista de autenticación que ya vienen incluida en Django/ copilot microsoft me indico que debia incluir en urlpatterns = [] el path de login y logout.
Solución:
importo el from django.contrib.auth import views as auth_views para importar la vista de autenticación y en urlpatterns =[] incluyo las rutas de login y logout y in-line suggestion me sugirió registrar la ruta de registro la cual no tenia registrada y que dirige al formulario de registro.
 
In-line suggestions para crear el login.html
creo el login.html dentro de templates in line suggestions me sugiere crear el div contenedor para el login. El metodo es post y envia las credenciales a django. elenvio de datos se protege con un token csrf, con {{form.as.p}} trae los campos del formulario (usuario y contraseña) y envia los datos ingeresados con el boton Iniciar sesión. además,  si el usuario no esta registrado muestra un parrafo "¿No tienes una cuenta?" y una url que envia al registro de nuevo usuario.

Prompt 7 (USO IA COPILOT MICROSOFT/IN-LINE SUGGESTIONS COPILOT GITHUB):
como implemento el cierre de sesión logout.
resultado IA:
La IA me indicó modificar la plantilla base.html incorporando una estructura condicional mediante user.is_authenticated para mostrar diferentes opciones de navegación según el estado de autenticación del usuario. Se agregó la visualización del nombre del usuario autenticado junto con la opción de cerrar sesión cuando existe una sesión activa. En caso contrario, se muestran las opciones para iniciar sesión y registrarse. Esta implementación permite adaptar dinámicamente el menú de navegación y cumplir con el requisito del Taller Final relacionado con la gestión de cuentas de usuario.
solución:
creo un menu dinamico en base.html que permita redireccionar al inicio que de la bienvenida al usuario y que permita cerrrar sesión. además, agrego first_name del admin desde el panel de django para poder probar: Bienvenido, {{ user.first_name }}. pero cambié el orden de las opciones del menú (bienvenida, inicio y cerrar sesión) 

La IA copilot me indica que debiera comenzar a restringir el hacer pedidos a usuarios no autenticados y configurar la redirección al login en settings.py con LOGIN_URL = /'login'/. 
Solución:
implemento form /django.contrib.auth.decorators import login_ required/ y agrego @login_required sobre la definición de pedido e implemento la redirección del login cuando se quiere hacer un pedido sin autenticar la cuenta. 


La IA copilot microsoft me indica que debo asociar el pedido a el usuario autenticado que hace un pedido. Me indica que debo importar el /from django.contrib.auth.models import User/ y dentro de pedido agregar usuario = models.ForeignKey(User, on_delete=models CASCADE).
Solución: 
Importo el /from django.contrib.auth.models import User/ para relacionar el usuario con el pedido   /usuario = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)/ que cada pedido queda asociado a un usuario y si un usuario se borra se borran todos sus pedidos, null = true permite que los pedidos ya registrados sigan existiendo sin usuario asociado. Blank=True no obliga a llenar los campos de formulario. 

Prompt 8 (USO IA COPILOT MICROSOFT/IN-LINE SUGGESTIONS COPILOT GITHUB):
debo crear la vista de mis pedidos donde el usuario vea solo los pedidos que ha el ha realizado.
resultado IA:
La IA propuso implementar la vista:  mis_pedidos() protegida mediante @login_required para garantizar que únicamente los usuarios autenticados puedan acceder a ella. También indicó utilizar la consulta Pedido.objects.filter(usuario=request.user) para obtener los pedidos que ha realizado el usuario con la sesión iniciada, asi el usuario solo ve sus compras no las que ha hecho otro usuario. además, sugirió ordenar los resultados mediante order_by('-fecha_pedido') para mostrar primero los pedidos más recientes y utilizar la función render() para enviar la lista de pedidos a una plantilla HTML encargada de mostrar el historial de compras. 
solución:
implemente una vista mis_pedidos() la cual sobre ella tiene /@login_required/ por que para acceder a ver los pedidos realizados se requiere el login del usuario. el usuario se loguea y se filtran los pedidos para mostrar los pedidos hechos por el usuario registrado y solo sus pedidos no pedidos de otros usuarios. ordenados de el pedido mas reciente por su fecha. finalmente se muestra el historial de compras del usuario logueado.

La IA microsoft me reconoce un error como al realizar pedido solo se debe usar el campo para telefono y cantidad. debia cambiar /form.cleaned_data[]/ por /request.user./ en email y first_name. además, reconozco que me falta registro el apellido y agrego el /apellido_cliente=request.user.last_name/

Prompt 9 (USO IA COPILOT MICROSOFT/IN-LINE SUGGESTIONS COPILOT GITHUB):
necesito crear la vista de mis_pedidos.html para poder mostrar los pedidos y ver si se estan filtrando solo los pedidos realizados pro el usuario autenticado.
resultado IA:
in-line suggestions me guía para hacer la vista .html de mis_pedidos  pero me da error de templates por que no me dio el {% endblock %} al final y la vista funciona correctamente.

La IA microsoft me indica agregar la sección mis_pedidos al menú dinamico 
solución con in-line suggestions:
dentro del { %if user.is_authenticated %} agrego /href="{% url 'mis_pedidos' %}">Mis pedidos/
 
Prompt 10 (USO IA COPILOT MICROSOFT/IN-LINE SUGGESTIONS COPILOT GITHUB):
Como protejo el comprobante cuando el pedido es registrado correctamente.
Resultado IA:
La IA copilot Microsoft  me indicó modificar la vista pedido_exitoso() para filtrar el comprobante por código y usuario autenticado al mismo tiempo. De esta forma, un usuario solamente puede acceder a los comprobantes asociados a su cuenta, mejorando la seguridad y evitando el acceso a compras pertenecientes a otros usuarios.
Solución:
Añado en la definición de pedido_exitoso @login_required y en /pedido=get_object_or_404/ agrego /usuario=request.user/ para proteger que solo el usuario que realizo el pedido pueda accdeder a ese comprobante.

con la Ayuda de In-line suggestions agrego el nombre, email y el telefono al comprobante en confirmación de datos en pedido_exitoso.html

Prompt 11 (USO IA COPILOT MICROSOFT/IN-LINE SUGGESTIONS COPILOT GITHUB):
Al cerrar sesión la pagina responde con error 405 ya que no existe el flujo para cerrar sesión y redireccionar al login.
resultado IA:
La IA indicó reemplazar el enlace de cierre de sesión por un formulario que realiza una solicitud POST hacia la ruta logout. Esto se debe a que Django 5 utiliza LogoutView, la cual por motivos de seguridad requiere una petición POST para finalizar una sesión. Se añadió un formulario con method="post" y el token de seguridad csrf_token, que protege contra solicitudes maliciosas. Cuando el usuario presiona el botón "Cerrar sesión", el navegador envía una petición POST a la URL de logout, Django ejecuta LogoutView, elimina la sesión activa y finalmente redirige al usuario a la página de inicio mediante la configuración next_page='inicio'. Esta modificación elimina el error HTTP 405 que se producía al intentar cerrar sesión mediante un enlace tradicional que realizaba una petición GET.
solución:
cambio el enlace de cierre de sesión asi que añado el formulario con solicitud tipo post con un token de seguridad en la solicitud /csrf/. ya no responde con error 405 ahora si se puede cerrar sesión. 

Prompt 11 (USO IA COPILOT MICROSOFT/IN-LINE SUGGESTIONS COPILOT GITHUB):
al iniciar sesión entrega un error 404. Redirige a la url http://127.0.0.1:8000/accounts/profile/ pero debiera redireccionar al inicio 
resultado IA:
El problema no es el login en sí. Django intenta enviarte a: /accounts/profile/ en settings agrega /LOGIN_REDIRECT_URL = 'inicio'/
Solución:
agregue el /LOGIN_REDIRECT_URL = 'inicio'/ en settings.py y ahora si redirecciona al inicio.

Prompt 12 (USO IA COPILOT MICROSOFT/IN-LINE SUGGESTIONS COPILOT GITHUB):
cuando ingreso a /api/juegos/ este muestra juegos que tienen disponible=false que debo agregar para que muestre solo los juegos disponibles.
resultado IA:
La IA me indico cambia el Juego.objects.all() por Juego.objects.filter(disponible=True) para mostrar solo los juegos disponibles.
solución:
cambio el Juego.objects.all() que muestra todos los juegos por el Juegos.objects.filter(disponible=true) para mostrar solo los que estan disponibles.

Prompt 13 (USO IA COPILOT MICROSOFT/IN-LINE SUGGESTIONS COPILOT GITHUB):
la api no permite buscar un juego especifico al realizar la busqueda devuelve todos los juegos disponibles ej: http://127.0.0.1:8000/api/juegos/?buscar=twister | devuelve todos los juegos.
resultado IA:
la IA me indico implementar el método get_queryset() dentro de JuegoViewSet para personalizar los datos que devuelve la API. Su función es obtener los juegos disponibles y permitir realizar búsquedas por nombre utilizando parámetros enviados en la URL. Para ello se utiliza self.request.GET.get('buscar'), que obtiene el valor enviado por el usuario en la URL, y posteriormente se aplica nombre__icontains para filtrar los juegos cuyo nombre contiene el texto buscado. Gracias a esta implementación, la API puede responder consultas como:

Solución:
Implemente el método get_queryset() dentro de views.py en JuegoViewSet. por lo tanto, la función ahora si filtra por el nombre del juego usando el nombre_icontains, lo que permite realizar las busquedas. y se hace el return del queryset filtrado para que la api devuelva únicamente los juegos que coincidan con el texto buscados que existen en la base de datos.

Prompt 14 (USO IA COPILOT MICROSOFT/IN-LINE SUGGESTIONS COPILOT GITHUB):
la IA no permite filtrar por id o nombre de categoria.
resultado IA:
La IA me indicó agregar un segundo filtro opcional llamado categoria. Cuando el usuario envía el parámetro en la URL, el QuerySet se filtra utilizando categoria_id. Como los filtros se aplican sobre el mismo QuerySet, es posible combinar categoría y nombre en una sola consulta.
solución:
la IA me indica que por mi modelo categoria lo mejor es filtrar por el id de la categoria, se usa el mismo método que se uso para filtrar juegos por nombre cambiando buscar por categorias.

Prompt 15 (USO IA COPILOT MICROSOFT/IN-LINE SUGGESTIONS COPILOT GITHUB):
el sistema no tiene restricción de permisos. es decir, cualquier persona puede modificar o eliminar un juego donde agrego la restricción de rutas y entrego access token y refresh token.
resultado IA:
La IA me facilito la configuración inicial de JWT en Django REST Framework. me sugirió agregar JWTAuthentication como mecanismo de autenticación predeterminado y configurar el tiempo de vida del token de acceso en 30 minutos mediante la sección SIMPLE_JWT del archivo settings.py, de acuerdo con los requisitos de la API privada.
Solución:
En settings.py configuré Django REST Framework para utilizar autenticación JWT mediante JWTAuthentication. Además, definí una duración máxima de 30 minutos para el token de acceso usando ACCESS_TOKEN_LIFETIME, cumpliendo con el requisito solicitado por el taller. y configuro el REFRESH_TOKEN_LIFETIME con duración de 1 dia para obtener un nuevo token de acceso cuando ya expirá. 

La IA me sugiere que registre las rutas para que los usuarios puedan obtener los tokens de acceso  y de renovación de JWT.
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView. ademas, Se configuró JWTAuthentication en settings.py y se agregaron las rutas /api/token/ y /api/token/refresh/. La primera permite obtener un access token y un refresh token utilizando las credenciales del usuario, mientras que la segunda permite renovar el access token cuando este expira.
solución:
from rest_framework_simplejwt.views /importo en urls.py/catalogo la vista en simple JWT./ import TokenObtainPairView /este se encarga de recibir las credenciales de usuario y contraseña, valida las credenciales, genera automaticamente token de acceso y de renovación y los devuelve en formato JSON y el TokenRefreshView devuelve una vista que permite renovar el acceso vencido usando el refresh de de un token valido. luego, importo el path correspondiente para poder navegar entre las rutas path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'), path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh').

Prompt 16 (USO IA COPILOT MICROSOFT/IN-LINE SUGGESTIONS COPILOT GITHUB):
como protejo las rutas para evitar que cualquiera pueda a acceder a las rutas
resultado IA:
la IA me indico a importar: from rest_framework.permissions import IsAuthenticatedOrReadOnly y agregar permission_classes = [IsAuthenticatedOrReadOnly] en las clases JuegoViewSet y CategoriaViewSet. para permitir consultas públicas mediante GET y restringir las operaciones de escritura (POST, PUT y PATCH) a usuarios autenticados. 
solución:
importo en views.py /from rest_framework.permissions import IsAuthenticatedOrReadOnly/ es un permiso de Django REST framework que permite que uno como usuario solo pueda obtener los juegos para todos los usuarios pero exige autenticación para operaciones como  crear, modificar o actualizar registros a través de la API.
la IA me habia indicado poner permission_classes = [IsAuthenticatedOrReadOnly] en el JuegoViewSet y en CategoriaViewSet. pero no en PedidosViewSet por lo tanto lo agregue por que pedido es una vista que más se debe de proteger. 

Encuentro el error de que en pedidos me deja ver y el sistema no deberia permitir ver los pedidos hechos por otros usuarios por lo tanto la IA me indica que debo cambiar en pedido e importar el from rest_framework.permissions import [IsAuthenticated] y agregarlo al ViewSet de pedidos.

Para registrarme no existia el registro.html por lo tanto extiendo de la base.html para hacer la vista del registro.
 Prompt 17 ( COPILOT GITHUB):
le digo a copilot que reordene y diseñe el formulario de acuerdo al diseño que hay en al hacer un pedido. ya que, in-line suggetions hicimos la base muy basica. además, noto que formulario muestra contraseña en ingles por lo tanto agrego  label='Contraseña' para que se vea en español.
solución:
se ve un formulario mas ordenado y llamativo. al registrarse ya no me da error: TemplateDoesNotExist.

Prompt 18 (COPILOT GITHUB):
el campo nombre no es obligatorio y como agrego las validaciones de contraseñas de django en el forms.py de registroForm.py
resultado IA:
el formulario ahora tiene validaciones para que el nombre sea obligatorio, las contraseñas ahora deben coincidir y cumplen las reglas definidas por django usando validate_password() los errores de sintaxis se muestran directamente en el formulario y no afecta la vista de registro.

Prompt 19 (COPILOT GITHUB):
Mejora la serialización de los modelos por que al principio del taller solo hice la definición pero especifique el que se mostraba al consulta la API.
Solución IA:
-en CategoriaSerializer: devuelve id, nombre y descripcion. 

-en JuegoSerializer: categoria devuelve el nombre legible. agotado indica si el juego está agotado y imagen devuelve una URL completa 

-en pedido: Protege los datos internos con read_only, Valida cantidad, disponibilidad y stock, Obtiene el usuario desde request.user, Usa transaction.atomic() y select_for_update(), para actualizar stock de forma segura, Descuenta el stock y marca disponible=False al llegar a cero y guarda el pedido con nombre, correo y precio del usuario/juego.

Prompt 20 (COPILOT GITHUB):
revisa mi views.py en JuegoViewSet y CategoriaViewSet, revisa que la API sea publica solo que se pueda ver, no crear, no modificar ni eliminar. Para usuarios sin sesión o que no sean staff. además, haz que los usuarios staff autenticados vean los juegos no disponibles y puedan hacer PATCH a un juegos. mientras que el usuario autenticado que no sea staff reciba error 403  al intentar modificar un juego. y en PedidoViewSet que las funciones que se permitan sean GET y POST sobre los pedidos propios asigna el usuario al pedido desde la creación con request.user y cuando se haga DELETE responda con error 405
Solución:
en JuegoViewSet: GET es publico y muestra solo juegos disponibles para usuarios STAFF pueden ver los no disponibles, solo STAFF puede hacer patch sobre los juegos. usuario que intente modificar un juego y no es STAFF recibe error 403. usuario sin sesión recibe 401.
en CategoriaViewSet: cambia a ReadOnlyModelViewSet lo cual solo permite ver las categorias queda como una API publica.
en PedidoViewSet: solo permite que accedan a ella usuarios autenticadosm geti lista los pedidos realizados por el usuario que accede al sistema. POST al hacer un pedido se le asigna el usuario desde el request.user. solo permite el GET y POST. DELETE responde con 405.

Prompt 21 (COPILOT GITHUB):
ordena el display de admin.py para añadir el usuario y username para filtrar por usuario y juego.
Resultado IA:
la ia añadio usuario al list display y permite busqueda por usuario. además, añadio un list_select_related para optimizar las consultas o busquedas a usuarios y juegos.

Prompt 22 (COPILOT GITHUB):
Orientame en configurar la seguridad y el uso de archivos estaticos del sistema.
Solución:
La IA me oriento en donde poner cada configuración de seguridad de acuerdo al taller. ademas, quito archivos .env .env.*
-SECRET_KEY desde la variable SECRET_KEY.
-DJANGO_ENV=production para activar configuración de producción.
-DEBUG=False por defecto en producción.
-DJANGO_ALLOWED_HOSTS para dominios permitidos.
-DJANGO_CSRF_TRUSTED_ORIGINS para formularios CSRF.
-localhost, 127.0.0.1 y [::1] en desarrollo.
-WhiteNoise para servir archivos estáticos.
-STATIC_ROOT en staticfiles/.
-JWT de acceso con duración de 30 minutos.
-.env y .env.* ignorados por Git.

Prompt 23 (COPILOT GITHUB):
el modelo vista estan usando ModelViewSet pero para que la API tenga permisos mas precisos debe usar mixins.
resultado IA:
Implemento GenericViewSet junto con mixins para elegir exactamente las acciones permitidas. Por ejemplo, JuegoViewSet tiene ListModelMixin, RetrieveModelMixin y UpdateModelMixin, pero no CreateModelMixin ni DestroyModelMixin. Esto evita que la API permita crear o eliminar juegos. ModelViewSet habría activado todas las operaciones CRUD automáticamente, por lo que sería más fácil permitir acciones que el taller no pide.

Prompt 24 (COPILOT GITHUB):
ordena el menu en un panel larteral como menu dinamico y el formulario de inicio debe seguir el formato de los otros formularios.
Solución:
La IA convirtio el mmenu que estaba en la parte superior derecha en un menú lateral dinámico que sigue que cuando no hay sesion iniciada muestra: Una bievenida con el first_name de usuario, inicio, mis pedidos y cerrar sesión cuando no hay sesión: muestra inicio, iniciar sesión y registrarse. sigue, el next que cuando quiero hacer un pedido pero tengo que iniciar sesión, si inicio sesión el sistema me redirige al pedido que queria registrar. ademas, rediseño el formulario de inicio de sesión el cual sigue la estetica del sistema.

Prompt 25 (COPILOT GITHUB):
reordena el menu dinamico para que sea un menu sandwich en dispositivos moviles. que en dispositivos moviles si apreto fuera del menu el menu se cierre. ademas, mejora la responsividad haciendo que el sistema se vea bien en movil, tablet y pc
solución:
la IA reordeno el menú lo hizo sandwich se cierra cuando uno toca fuera de el. el sistema se no se deforma en dispositivos moviles y tablets.

Prompt 26 (COPILOT GITHUB):
La web no permite que se vea completamente la tabla de mis pedidos y corta el header que contiene el icono del menú.
Solución IA:
Se implementó una mejora de responsividad en la vista Mis Pedidos. En dispositivos móviles, la tabla tradicional se transforma en un formato tipo tarjeta para evitar desbordamientos horizontales y mejorar la legibilidad. Cada pedido muestra claramente su código, juego, fecha, cantidad y total, adaptándose al ancho disponible de la pantalla. Además, se ajustó el diseño para facilitar la visualización y navegación en dispositivos de menor resolución.

Prompt 27(COPILOT GITHUB):
en mis pedidos el precio total no se muestra formateado en pesos chilenos.
Se agregó una transformación en la vista mis_pedidos para formatear el valor total de cada pedido antes de enviarlo al template.

Prompt 28 (COPILOT MICROSOFT):
Al subir el repositorio a render el sistema se carga sin fotos cuando las abro en una nueva pestaña esta devuelve error 404 NOT FOUND.
El problema que reconoce la IA es que en el render tengo DEBUG = false, y en settings.py tengo if debug settings entonces me indica cambiar eso.
Solución:
cambio if settings.debug por urlpatterns += static(...) para poder cargar los archivos media correctamente y añado:
STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
para poder cargar archivos estaticos correctamente.

Prompt 29: (COPILOT MICROSOFT):
En Render los archivos multimedia siguen devolviendo error 404 y no cargan las imágenes en el sitio aunque quité if settings.DEBUG: en urls.py. ¿Cuál es el error y cómo se soluciona?
RESULTADO IA:
Error detectado: En settings.py, al desplegar en Render con DJANGO_ENV=production, DEBUG queda en False. Aunque en urls.py se había dejado urlpatterns += static(...) sin el if settings.DEBUG:, la función django.conf.urls.static.static() comprueba internamente if not settings.DEBUG: y devuelve una lista vacía ([]). Por eso en producción no se registraba la ruta /media/ y las imágenes devolvían 404 Not Found.
Solución: En urls.py se reemplazó static(...) por una ruta explícita con re_path y la vista django.views.static.serve, importando re, settings desde django.conf, re_path desde django.urls y serve desde django.views.static. De esta forma, cuando MEDIA_URL es una ruta local, Django registra ^media/(?P<path>.*)$ apuntando a serve con document_root=settings.MEDIA_ROOT, sirviendo las imágenes de media/ tanto en desarrollo (DEBUG=True) como en Render (DEBUG=False).
