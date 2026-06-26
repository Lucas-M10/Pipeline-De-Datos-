
import requests 
from bs4 import BeautifulSoup
import time
from urllib.parse import urljoin

# #Declaramos la constante que tendra la URL del sitio y tambien le enviamos la solicitud al servidor con .get 
# URL = "https://books.toscrape.com/" 

# RATING_MAP = {"one":   1, 
#               "two":   2,
#               "three": 3,
#               "four":  4,
#               "five":  5 }

# def convertir_rating (palabra:str):
#     palabra = palabra.lower ().strip ()
#     aux = RATING_MAP.get (palabra, 0)
#     return aux

# def scrapear_pagina (url):

#     try :
#         #Creamos la solicitud que le pedira extraer los datos al servidor
#         solicitud = requests.get (url, timeout= 10)

#         if solicitud.status_code != 200:
#             print (f"Error en el URL {url}")
#             return [], None

#         #Creamos la variable que nos ayudara a navegar por el html 
#         soup = BeautifulSoup(solicitud.text, "html.parser")
#         libros = []
    
#         for articulo in soup.find_all ("article", class_= "product_pod"):
            
#             titulo = articulo.find("h3").find("a")["title"]

#             precio_str = articulo.find("p", class_ ="price_color").text
#             precio = float (precio_str.replace("Â£", ""))

#             rating = articulo.find ("p", class_= "star-rating")["class"][1]
#             rating = convertir_rating (rating)

#             URL_AUX = articulo.find("h3").find ("a")["href"]
#             URL_COMPLETO = urljoin (url, URL_AUX)

#             libros.append ({
#                 "titulo": titulo,
#                 "precio": precio,
#                 "rating": rating,
#                 "url": URL_COMPLETO
#             })
            
#         siguiente = soup.find ("li", class_="next")
#         url_siguiente = None

#         if siguiente:
#             href = siguiente.find("a")["href"]
#             url_siguiente = urljoin(url, href)
#             return libros, url_siguiente


#     except requests.exceptions.Timeout :
#         print (f"Timeout en {url}")
#         return [], None
    
#     except Exception as error:
#         print (f"Error inesperado: {error}")
#         return [], None
    

# libros_paguina1, siguiente_url = scrapear_pagina (URL)
# print (libros_paguina1[0])

# print (f"URL siguiente: {siguiente_url}")

# def obtener_categoria (url_libro):
#     #Utilizamos el try por si falla la peticion al servidor 
#     try:
#         #relizamos la peticion 
#         solicitud = requests.get (url_libro, timeout=10)

#         #Si hubo algun error que entre en el bloque 
#         if solicitud.status_code != 200:
#             return None

#         #Parseamos el html en un texto navegable 
#         soup = BeautifulSoup (solicitud.text, "html.parser")

#         #Guardamos el texto que encontramos en la etiqueta ul y la clase breadcrumb
#         breadcrumb = soup.find ("ul", class_ = "breadcrumb")

#         #Si es que encontro algo entonces entra en el bloque y devolveme todos los que tienen esa etiqueta 
#         if breadcrumb:
#             items = breadcrumb.find_all ("li")

#             #Si items tiene mas de 4 o 4 elementos retorname el item 3 (ahi es donde estara la categoria)
#             if len(items)>= 3:
#                 return items[2].text.strip()
        
#         return None
    
#     #Manejamos las excepciones si es que falla en bloque try 
#     except requests.exceptions.Timeout:
#         print (f"Error en {url_libro}")
#         return None

#     except Exception as error:
#         print (f"Error en {url_libro}: {error}")
#         return None


#Aca esta el while que recorrera las paginas 
# libros_totales = []
# url_actual = URL
# pagina = 1

# cont=0

# for libro in libros_totales:
#     libro["categoria"]= obtener_categoria(libro['url'])
#     time.sleep(0.2)
#     cont+=1

#     if cont % 50 ==0:
#         print (f"{cont}/{len(libros_totales)} Libros Completados")

# for libro in libros_totales[:3]:
#     print (libro)

# while url_actual:
#     libros, url_siguiente = scrapear_pagina (url_actual)
#     libros_totales.extend (libros)

#     print (f"Pagina: {pagina}, cantidad de libros: {len(libros)}, libros totales: {len(libros_totales)}")

#     url_actual = url_siguiente
#     pagina += 1
#     time.sleep (1)
#     print (url_actual)

# print (f"\nScraping completo: {len(libros_totales)} libros encontrados")


def datos_autor (autor_name, key_autor):
    try:
        url_autor = f"https://openlibrary.org/search/authors.json?q={autor_name}"
        url_nation = f"https://openlibrary.org/authors/{key_autor}.json"

        respuesta = requests.get (url_autor, timeout=50)
        respuesta_2= requests.get (url_nation, timeout=50)

        if respuesta.status_code != 200 or respuesta_2.status_code != 200:
            print ("Error al conectarse con el servidor ")
            return None, None
        
        datos = respuesta.json()
        datos_2 = respuesta_2.json ()

        if not datos['docs']:
            print (f"El autor {autor_name} no se encontro")
            return None, None

        if not datos_2['remote_ids']:
            print (f"Error no se encontro la nacionalidad")
        
        for i in datos['docs']:

            if not i.get ('birth_date')== None:
                birth_date = i.get ('birth_date')

        remote_ids= datos_2.get ("remote_ids", 0)
        wiki_id = remote_ids.get ("wikidata", 0)

        autor = max(datos['docs'], key=lambda x: x.get("work_count", 0))

        return {
            "nombre": autor.get ("name", None),
            "id_externo": autor.get ("key", None), 
            "año_nacimiento": birth_date,
            "work_count": autor.get ("work_count", None),
            "api_cource": "OpenLibrary + Wikidata"
        }, wiki_id
    
    except requests.exceptions.Timeout:
        print (f"Timeout enriquecimiento autor: {autor_name}")
        return None, None
    
    except Exception as error:
        print (f"Error al buscar datos del autor: {autor_name}: {error}")
        return None, None
    

nombre = 'BookNation'
key = 'OL10035774A'

autor_info, id_wiki = datos_autor (nombre, key )

print (f"{autor_info} \n clave wikidata: {id_wiki}")

