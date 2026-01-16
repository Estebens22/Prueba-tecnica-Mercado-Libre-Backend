🧠 ML Items API – Mercado Libre Technical Challenge

API construida con FastAPI que expone un catálogo de ítems de MercadoLibre y un endpoint de predicción de condición (new / used) utilizando un modelo de Machine Learning entrenado previamente.

El objetivo del proyecto es demostrar un flujo end-to-end que cubre:
- Exposición de datos vía API
- Integración de un modelo de ML en producción
- Validación estricta de contratos
- Testing automatizado

⸻

🏗️ Arquitectura General

El proyecto está dividido conceptualmente en dos capas:
	1.	Backend API (FastAPI)
- Manejo de requests
- Validación de inputs
- Exposición de endpoints REST
- Orquestación del modelo
	2.	ML Inference Layer
- Feature engineering consistente con training
- Modelo serializado (joblib)
- Predicción + score de confianza

La validación de entrada se realiza antes de invocar el modelo para garantizar predicciones confiables.

⸻

🚀 Cómo correr el proyecto

1️⃣ Crear entorno virtual (opcional pero recomendado)

```
python3 -m venv .venv
source .venv/bin/activate
```

2️⃣ Instalar dependencias

```
pip install -r requirements.txt
```

3️⃣ Levantar la API
```
uvicorn app.main:app --reload
```

La API quedará disponible en:
```
http://127.0.0.1:8000
```

Swagger / OpenAPI:

```
http://127.0.0.1:8000/docs
```

📌 Endpoints disponibles


Listar ítems (paginado)
```
GET /items/{item_id}
```

Buscar ítems
```
GET /items/search?q=lego&min_price=100&condition=new
```

Parámetros soportados:
- q: texto libre
- min_price, max_price
- condition: new | used

🤖 Predicción de condición (ML)
```
POST /items/predict-condition
```

Payload de ejemplo
```
{
  "id": "TEST123",
  "title": "iPhone nuevo sellado en caja",
  "price": 1200,
  "initial_quantity": 5,
  "available_quantity": 5,
  "category_id": "MLA1055",
  "accepts_mercadopago": true,
  "shipping": { "free_shipping": true },
  "pictures": [{}]
}
```

Respuesta

```
{
  "predicted_condition": "new",
  "confidence": 0.91
}
```

📌 Si faltan campos obligatorios, la API responde 422 Unprocessable Entity.

### 🧪 Testing

El proyecto incluye tests unitarios de API usando pytest y TestClient.

```
pytest
```

Los tests cubren:
- Health check
- Listado y búsqueda de ítems
- Predicción ML
- Validación de inputs inválidos

⸻

## 📁 Estructura del proyecto

```
backend/
├── app/
│   ├── data/
│   │   └── items.json              # Dataset de ejemplo
│   ├── ml/
│   │   ├── feature_builder.py      # Feature engineering (inference)
│   │   └── models/
│   │       └── new_used_model.pkl  # Modelo entrenado
│   ├── main.py                     # Entry point FastAPI
│   ├── routes/
│   │   └── items.py                # Endpoints
│   ├── schemas/
│   │   ├── item.py                 # Schemas de dominio
│   │   └── prediction.py           # Schemas ML
│   └── services/
│       ├── items_service.py        # Lógica de items
│       └── prediction_service.py   # Lógica ML
├── tests/
│   └── test_items.py               # Tests unitarios
├── requirements.txt
└── README.md
```

🧠 Decisiones técnicas destacadas
- Separación clara entre API y ML
- Feature engineering consistente entre training e inference
- Validación estricta con Pydantic (fail fast)
- Modelo desacoplado del backend
- Tests como mecanismo de contrato

⸻

⚠️ Notas
- El dataset utilizado es una muestra local del dataset original de MercadoLibre.
- El modelo fue entrenado previamente y se utiliza únicamente en modo inferencia.