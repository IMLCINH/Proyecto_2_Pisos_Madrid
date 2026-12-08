# 🏠 Proyecto 2 - Predicción de Precio de Pisos en Madrid

**Autor:** Iván
**Proyecto:** Predicción de precios de vivienda en Madrid

## 📋 ¿Qué hace este proyecto?

Predice el precio de un piso en Madrid según su barrio, metros, habitaciones, baños y planta. Como lo que hace Idealista, pero hecho por mí.

## 📊 Datos

- **300 pisos** de Madrid
- Barrios: Malasaña, Chamberí, Salamanca, Lavapiés, Carabanchel, Vallecas, Chamartín, Arganzuela
- Variables: barrio, metros, habitaciones, baños, planta, precio

## 🔍 Resultados

**Precio medio por barrio:**
- Salamanca: 392.603 € (el más caro)
- Chamartín: 365.000 € aprox.
- Vallecas: 203.284 € (el más barato)

Casi el doble de precio entre el barrio más caro y el más barato.

## 🤖 Modelo

Usé **Random Forest Regressor** con 100 árboles.

**Resultados del modelo:**
- **Error medio (MAE):** 16.894 €
- **Precisión (R2):** 0.976 (97,6%)

Es decir, el modelo acierta el precio con solo 16.894 € de error medio en pisos de 300.000 €.

## 💡 Ejemplo real

Un piso en **Salamanca, 80m, 3 habitaciones, 2 baños, planta 3** valdría:

### **341.619 €**

## 🛠️ Herramientas

- Python
- Pandas
- Scikit-learn
- Matplotlib
- Google Colab

## ✅ Conclusión

El barrio es la variable que más influye en el precio. Con los metros y el barrio ya se puede predecir el precio de un piso en Madrid con mucha precisión.
