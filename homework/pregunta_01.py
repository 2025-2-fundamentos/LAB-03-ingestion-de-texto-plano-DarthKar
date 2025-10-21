"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta.
"""

# pylint: disable=import-outside-toplevel

import pandas as pd

def pregunta_01():
    """
    Construya y retorne un dataframe de Pandas a partir del archivo
    'files/input/clusters_report.txt'. Los requierimientos son los siguientes:

    - El dataframe tiene la misma estructura que el archivo original.
    - Los nombres de las columnas deben ser en minusculas, reemplazando los
      espacios por guiones bajos.
    - Las palabras clave deben estar separadas por coma y con un solo
      espacio entre palabra y palabra.


    """
    import pandas as pd
import re

def pregunta_01():
    """
    Construya y retorne un dataframe de Pandas a partir del archivo
    'files/input/clusters_report.txt'.

    - El dataframe tiene la misma estructura que el archivo original.
    - Los nombres de las columnas deben ser en minusculas, reemplazando los
      espacios por guiones bajos.
    - Las palabras clave deben estar separadas por coma y con un solo
      espacio entre palabra y palabra.
    """
    with open("files/input/clusters_report.txt", "r") as file:
        lines = file.readlines()

    lines = [line.strip() for line in lines if line.strip()]
    data_lines = lines[3:]

    clusters = []
    current_cluster = []
    for line in data_lines:
        if re.match(r"^\d+", line):
            if current_cluster:
                clusters.append(" ".join(current_cluster))
                current_cluster = []
            current_cluster.append(line)
        else:
            current_cluster.append(line)
    clusters.append(" ".join(current_cluster))
    data = []
    for cluster in clusters:
        match = re.match(
            r"^\s*(\d+)\s+(\d+)\s+([\d,]+)\s+%\s+(.*)$", cluster
        )
        if match:
            numero = int(match.group(1))
            cantidad = int(match.group(2))
            porcentaje = float(match.group(3).replace(",", "."))
            palabras = match.group(4)
            palabras = re.sub(r"\s+", " ", palabras) 
            if palabras.endswith("."):
              palabras = palabras.replace(".", "")
            data.append([numero, cantidad, porcentaje, palabras])
    df = pd.DataFrame(
        data,
        columns=[
            "cluster",
            "cantidad_de_palabras_clave",
            "porcentaje_de_palabras_clave",
            "principales_palabras_clave",
        ],
    )
    df["principales_palabras_clave"] = df["principales_palabras_clave"].str.replace(r",\s*", ", ", regex=True)
    df["principales_palabras_clave"] = df["principales_palabras_clave"].str.strip()

    return df


print(pregunta_01())
