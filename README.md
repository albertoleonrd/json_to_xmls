# JSON a XLSX Converter

Una herramienta simple para convertir archivos JSON a formato XLSX (Excel), especialmente diseñada para datos de tipo diccionario o glosario.

## Características

- Convierte archivos JSON individuales o directorios completos a formato Excel
- Preserva la estructura de los datos JSON en hojas de cálculo
- Maneja correctamente caracteres especiales y Unicode

## Requisitos

- Python 3.6 o superior
- Bibliotecas: pandas, openpyxl

## Instalación

1. Clone o descargue este repositorio:

```bash
git clone https://github.com/su-usuario/json_to_xmls.git
cd json_to_xmls
```

2. Instale las dependencias necesarias:

```bash
pip install pandas openpyxl
```

## Uso

### Convertir un archivo JSON individual

```bash
python json_to_xlsx_converter.py archivo.json
```

Esto generará un archivo `archivo.xlsx` en el mismo directorio.

### Especificar un archivo de salida

```bash
python json_to_xlsx_converter.py archivo.json -o salida.xlsx
```

### Procesar un directorio completo

```bash
python json_to_xlsx_converter.py directorio_json/
```

Esto convertirá todos los archivos `.json` en el directorio a archivos `.xlsx` correspondientes.

### Procesar un directorio y guardar en otro directorio

```bash
python json_to_xlsx_converter.py directorio_json/ -o directorio_xlsx/
```

## Formato de entrada esperado

El script espera un archivo JSON que contenga una lista de objetos. Por ejemplo:

```json
[
  { 
    "id": "D5F39E81", 
    "term": "morning", 
    "pronunciation": "/ˈmɔːr.nɪŋ/", 
    "part_of_speech": "noun", 
    "level": "A1", 
    "definition": "the first half of the day, from the time when the sun rises or you wake up until the middle of the day" 
  },
  { 
    "id": "A7B23C45", 
    "term": "evening", 
    "pronunciation": "/ˈiː.vənɪŋ/", 
    "part_of_speech": "noun", 
    "level": "A1", 
    "definition": "the part of the day between the afternoon and the night" 
  }
]
```

## Formato de salida

El archivo XLSX resultante tendrá una hoja de cálculo con todas las propiedades de los objetos JSON como columnas.

## Licencia

Este proyecto está licenciado bajo la Licencia MIT - vea el archivo [LICENSE](LICENSE) para más detalles.