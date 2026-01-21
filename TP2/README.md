
# TP2: Redes Definidas por Software  
FIUBA - TP2 de la materia Redes (75.43)

## Cómo Usar

Este proyecto permite simular y probar redes definidas por software utilizando herramientas como `iperf` para medir el rendimiento del tráfico de red y `mininet` para simular topologías de red. Las principales funcionalidades se gestionan a través de un `Makefile`.

### Comandos Disponibles:

#### **1. Configurar el Firewall**  
Este comando ejecuta un script para configurar reglas de firewall necesarias para la simulación.  
```bash
make firewall
```

#### **2. Crear una Cadena de Switches**  
Crea una topología de red en cadena con un número especificado de switches. El tamaño de la cadena se puede ajustar modificando la variable `SIZE` en el `Makefile` o pasando un valor en línea.  
Por defecto, el tamaño es de 5 switches.  
```bash
make chain
```
Para especificar el tamaño de la cadena:  
```bash
make chain SIZE=10
```

#### **3. Enviar Tráfico**  
Envía un mensaje utilizando `iperf` desde el host configurado (`HOST`) al puerto especificado (`PORT`). Soporta protocolos `tcp` y `udp`, definidos por la variable `TYPE`. Además, si se desea, se puede especificar un puerto de origen mediante la variable `SENDER_PORT`, si no se especifica, el sistema operativo elegirá uno automáticamente.  
```bash
make send
```
- Para modificar las variables directamente:  
```bash
make send HOST=10.0.0.2 PORT=5001 TYPE=udp SENDER_PORT=12345
```
Si no se especifica `SENDER_PORT`, el sistema operativo elegirá automáticamente un puerto de origen.

#### **4. Escuchar Tráfico**  
Abre un servidor utilizando `iperf` para escuchar tráfico en el puerto especificado (`PORT`) y protocolo (`TYPE`).  
```bash
make listen
```
- Para escuchar en otro puerto o protocolo:  
```bash
make listen PORT=8080 TYPE=udp
```

### Flujo Típico de Uso:
1. Configurar las reglas del firewall:  
   ```bash
   make firewall
   ```
2. Crear la topología de switches:  
   ```bash
   make chain SIZE=3
   ```
3. Escuchar en el nodo receptor:  
   ```bash
   make listen PORT=5001 TYPE=tcp
   ```
4. Enviar tráfico desde el nodo emisor:  
   ```bash
   make send HOST=10.0.0.2 PORT=5001 TYPE=tcp SENDER_PORT=12345
   ```

---

## Dependencias

### Repositorios Necesarios

> [¡IMPORTANTE!]  
> Para ejecutar el trabajo práctico con POX, es necesario clonar el siguiente repositorio en la raíz del proyecto:  

```bash
git clone git@github.com:noxrepo/pox.git
```

Y asegurate de estar en la rama ```fangtooth```.

### Herramientas Necesarias

1. **iperf**  
   Este proyecto utiliza `iperf` para medir el rendimiento de tráfico de red. Para instalarlo:  
   ```bash
   sudo apt install iperf
   ```

2. **Mininet**  
   Mininet es fundamental para simular topologías de red. Asegúrate de tenerlo instalado antes de ejecutar las simulaciones.  

3. **POX**  
   Controlador SDN basado en Python, requerido para gestionar los switches virtuales.

### Configuración Adicional

Este proyecto utiliza herramientas como `black` y `flake8` para mantener el formato y la calidad del código.

1. Instalar dependencias del proyecto:  
   ```bash
   pip install -r requirements-dev.txt
   ```

2. Configurar los hooks de pre-commit:  
   ```bash
   pre-commit install
   ```

3. Formatear el código:  
   ```bash
   black .
   ```

4. Ejecutar el linter:  
   ```bash
   flake8 .
   ```

---

### Resumen de Dependencias:

- **Mininet**: Simulación de redes.  
- **POX**: Controlador SDN.  
- **iperf**: Herramienta de medición de tráfico de red.  
- **Python**: Scripts para configurar y probar la topología.  
- **Black/Flake8**: Herramientas de formateo y linting.  

> **IMPORTANTE:** Antes de ejecutar cualquier comando, asegúrate de que todas las dependencias estén correctamente instaladas.

---
