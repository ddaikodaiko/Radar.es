import os #para leer las rutas de las carpetas
import pandas as pd 
from lxml import etree #para construir el documento

def xml_a_csv():
    #recoge la ruta exacta de donde está el script.
    script_dir = os.path.dirname(__file__)
    xml_path = os.path.join(script_dir,"..","Data","context.xml")
   
    csv_path = os.path.join(script_dir,"..", "Data","context.csv")
    #la ruta de guardado del csv
    
    #cargar el xml
    parser = etree.XMLParser(recover=True)
    tree = etree.parse(xml_path, parser)
    #local-name() nos sirve para pasar de los namespaces (el _0: que viene en los nombres)
    #"//" busca en todo alrchivo
    #"[@id] significa que busca aquellos conteniendo un atributo id"
    radares = tree.xpath("//*[local-name()='predefinedLocation' and @id]")
    lista_datos = []
    
    for r in radares:
        #para cada objeto radar encontrado recoge el id, latitud y longitud, además de la carretera.
        lat = r.xpath(".//*[local-name()='latitude']/text()")
        lon = r.xpath(".//*[local-name()='longitude']/text()")
        via = r.xpath(".//*[local-name()='tpegDescriptorType' and text()='linkName']/parent::*//*[local-name()='value']/text()")
        
        #guardamos los datos en un diccionario (DENTRO del for para que lo haga por cada radar)
        lista_datos.append({
            'id': r.get('id'),
            'latitud': lat[0] if lat else "N/A",
            'longitud': lon[0] if lon else "N/A",
            'carretera': via[0] if via else "DESCONOCIDA",
        })


    #creamos el dataframe y guardamos (FUERA del for, una sola vez al terminar)
    df = pd.DataFrame(lista_datos) 
    df.to_csv(csv_path, index=False)
    print(f"Hecho. Guardado en {csv_path}")

#Punto de entrada al script (AL MARGEN IZQUIERDO, fuera de la función)
if __name__ == "__main__":
    xml_a_csv()
