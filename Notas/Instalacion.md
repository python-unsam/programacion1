# Instalación del software y organización interna del curso

## Instalación de Python en tu computadora

Lo único que es fundamental tener instalado para hacer este curso es Python 3.12 o más nuevo. El curso no depende de un sistema operativo particular o un entorno de desarrollo específico.

Con esto aclarado, casi todo el curso involucra aprender a escribir scripts y correr pequeños programas que leen datos de archivos. Por lo tanto, tendrás que asegurarte de poder trabajar con comodidad con archivos. Esto involucra principalmente usar un editor de textos para crear programas en Python y poder correrlos desde la terminal.

Las primeras clases vamos a insistir en que uses las herramientas más primitivas, por motivos didácticos: simplemente un editor de textos y correr Python desde la línea de comandos. Luego, te sugerimos pasar a un entorno de desarrollo integrado (IDE) más amigable.

Algunas personas pueden querer hacer este curso usando el entorno de las Jupyter Notebooks. **No lo recomendamos.** A pesar de que estas notebooks son geniales para experimentar, muchos de los ejercicios de este curso están relacionados con la organización de programas. Esto incluye trabajar con funciones, módulos, importar y rehacer código cuyo código fuente puede estar repartido en diferentes archivos. En nuestra experiencia, es difícil reproducir este tipo de entorno de trabajo en una notebook Jupyter.

## Repositorio 

El curso está alojado en un repositorio github. Lo vamos modificando a medida que pasa el tiempo. Por eso no te recomendamos clonarlo. En todo caso, preferimos que lo hagas hacia el final del curso, cuando los contenidos estén más estables. Por ese mismo motivo no te recomendamos adelantarte mucho en los contenidos. Por más que subamos clases por adelantado, las estaremos cambiando frecuentemente. 

Sí te recomendamos bajarte y descomprimir el archivo [Ejercicios.zip](./Ejercicios.zip). Este archivo contiene una carpeta `/ejercicios_python` y un subdirectorio por clase donde esperamos que hagas los ejercicios del curso, además de otro subdirectorio `/ejercicios_python/Data` con algunos archivos de datos que usaremos en los ejemplos y ejercicios. Lo ideal es que te bajes esto a tu máquina y crees tus programas `.py` en las subcarpetas de `/ejercicios_python` correspondientes a cada clase.

## La instalación 

El intérprete de Python puede descargarse de [Python.org](https://www.python.org/). La idea es comenzar usando esta instalación básica las primeras clases. 

Luego te propondremos usar [Spyder](https://www.spyder-ide.org/) como entorno de desarrollo.  Spyder es un entorno de desarrollo de Python diseñado para quienes trabajan en ciencia, ingeniería y análisis de datos (para quienes usen R, el Spyder es al Python como el R-Studio al R).

Una posibilidad es descargarse [Anaconda](https://www.anaconda.com/download), que es una distribución libre y abierta de los lenguajes Python y R, utilizada en ciencia de datos, y aprendizaje automático. La ventaja de esta descarga es que ya trae el Python, el Spyder y una serie de módulos preinstalados para trabajar con datos y aprendizaje automático.

Tené en cuenta que, según los términos de uso de Anaconda vigentes desde julio de 2025, su uso gratuito en universidades está limitado a fines educativos no comerciales y requiere registrarse en su programa académico con tu mail institucional (y renovar ese registro cada año). Una alternativa libre y sin esas restricciones es [Miniforge](https://conda-forge.org/download/), que instala Python y el gestor de paquetes `conda` usando los paquetes de la comunidad conda-forge. Con Miniforge instalado, podés instalar el Spyder y las bibliotecas que usamos en el curso escribiendo en la terminal:

```bash
conda install spyder numpy pandas matplotlib seaborn
```
