# File Transfer


## Demos

Para correr la simulación de mininet (3 clientes / 1 server):
```bash
make demo
```

Y si deseas que el servidor cuente con otro protocolo puedes enviarlo de la manera siguiente:

```bash
export PROTOCOL=(snw/tcp)
```

Una vez que la demo "predeterminada" termine, antes de salir, puedes intereactuar con las terminales de mininet y usar los siguientes comandos para seguir spawneando clientes.


```bash
make server PROTOCOL=(protocolo)
```

```bash
make upload FILE=(archivo) PROTOCOL=(protocolo)
```

```bash
make download FILE=(archivo) PROTOCOL=(protocolo)
```

- Los protocolos disponibles: [snw, tcp]
- Los archivos disponibles: [download, upload_tcp, upload_snw]


## Pruebas

Para probar la descarga y subida de archivos de distinto tamaño puedes correr
el siguiente comando para limpiar las carpetas de prueba:

```bash
make clean
```

Y para correr los tests usar:

```bash
make test
```

## Dependencias


Para poder mantener el orden y correcto formato de el codigo, este proyecto exige una serie de dependencias, sando el siguiente comando se pueden instalar.

```bash
pip install -r requirements-dev.txt
```

Entre estas se encuentran `pre-commit` lo cual nos obliga a solo poder commitear una vez que hayamos estandarizado nuestro formato de codigo.

```bash
pre-commit install
```

Una vez instalados los hooks del pre-commit, tambien puedes correr el formateador y el linter por separado

Para correr el formateador `black` puedes usar:

```bash
black .
```

Para correr el linter `flake8` puedes usar:

```bash
flake8 .
```

> ## IMPORTANTE: Tener instalado mininet.

## Uso

Los comandos para usar el server, upload y download son los siguientes, en orden

```bash
python3 start-sever.py [-h] [-v | -q | -t] [-H ADDR] [-p PORT] [-s DIR_PATH] [-P {snw,tcp}]
```

```bash
python3 upload.py [-h] [-v | -q | -t] [-H ADDR] [-p PORT] [-s FILEPATH] [-n FILENAME] [-P {snw,tcp}]
```

```bash
python3 download.py [-h] [-v | -q | -t] [-H ADDR] [-p PORT] [-d FILEPATH] [-n FILENAME] [-P {snw,tcp}]
```
Es importante que los filepath existan y que, de correr tanto el server como alguno de los clientes localmente,
que estos sean distintos. 

## POX TP 2
```bash
https://github.com/MurphyMc/pox.git # Rama fangtooth
```