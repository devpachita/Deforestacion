# Instalación y Ejecución del Proyecto

## 1. Activar el entorno virtual

El proyecto incluye un entorno virtual (`.venv`) con las dependencias necesarias. Desde la carpeta raíz del proyecto (`Deforestacion`), actívelo utilizando PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Si el entorno virtual funciona correctamente, puede continuar con el siguiente paso.

---

## 2. Instalar dependencias (opcional)

Si el entorno virtual presenta problemas o desea crear uno nuevo, genere un entorno virtual e instale las dependencias del proyecto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

---

## 3. Iniciar la API

Desde la carpeta raíz del proyecto (`Deforestacion`), ejecute:

```powershell
uvicorn api.main:app --reload
```

Si aparece un error indicando que `uvicorn` no está instalado, ejecute:

```powershell
pip install -r requirements.txt
```

y vuelva a intentar iniciar la API.

---

## 4. Abrir la interfaz web

Una vez que la API esté en ejecución, abra el archivo:

```text
web kit/index.html
```

en cualquier navegador moderno.

---
## Solución de problemas

* **Error al activar el entorno virtual en PowerShell**

  Ejecute:

  ```powershell
  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
  ```

  y vuelva a intentar la activación.

* **Error: `No module named uvicorn`**

  Instale las dependencias:

  ```powershell
  pip install -r requirements.txt
  ```

* **La página web no carga correctamente**

  Verifique que la API esté ejecutándose antes de abrir `index.html`.
