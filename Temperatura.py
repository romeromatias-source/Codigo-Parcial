def temperatura_media_alta(temperaturas, umbral):
    promedio = sum(temperaturas) / len(temperaturas)
    return promedio > umbral

temperaturas = [18, 22, 25, 20, 21]
umbral = 20

resultado = temperatura_media_alta(temperaturas, umbral)
print(resultado)

# Parámetros formales: temperaturas, umbral 
# Parámetros actuales: [18, 22, 25, 20, 21], 20
# Invocación: temperatura_media_alta([18, 22, 25, 20, 21], 20)