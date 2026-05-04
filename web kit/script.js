const dropZone = document.querySelector(".upload");
const fileInput = document.getElementById("fileInput");
const percentageEl = document.getElementById("percentage");

// Crear preview de imagen
let previewImg = document.createElement("img");
previewImg.style.maxWidth = "100%";
previewImg.style.borderRadius = "12px";
previewImg.style.display = "none";

dropZone.appendChild(previewImg);

// ============================
// 📥 DRAG & DROP
// ============================
dropZone.addEventListener("click", () => fileInput.click());

dropZone.addEventListener("dragover", (e) => {
  e.preventDefault();
  dropZone.style.borderColor = "#2E7D32";
});

dropZone.addEventListener("dragleave", () => {
  dropZone.style.borderColor = "#66BB6A";
});

dropZone.addEventListener("drop", (e) => {
  e.preventDefault();
  const file = e.dataTransfer.files[0];
  handleFile(file);
});

fileInput.addEventListener("change", () => {
  const file = fileInput.files[0];
  handleFile(file);
});

// ============================
// 🧠 MANEJO DE IMAGEN
// ============================
function handleFile(file) {
  if (!file || !file.type.startsWith("image/")) {
    alert("Sube una imagen válida");
    return;
  }

  // Mostrar preview
  const reader = new FileReader();
  reader.onload = () => {
    previewImg.src = reader.result;
    previewImg.style.display = "block";
    dropZone.querySelector("p").style.display = "none";
  };
  reader.readAsDataURL(file);

  // Enviar a API
  sendToAPI(file);
}

// ============================
// 🚀 FETCH A LA API
// ============================
async function sendToAPI(file) {
  percentageEl.innerText = "Analizando...";

  const formData = new FormData();
  formData.append("file", file);

  try {
    const res = await fetch("http://localhost:8000/predict", {
      method: "POST",
      body: formData
    });

    const data = await res.json();

    const percentage = data.data.percentage.toFixed(2);

    // Mostrar resultado
    percentageEl.innerText = percentage + "%";

    updateResultUI(percentage);

  } catch (error) {
    console.error(error);
    percentageEl.innerText = "Error";
  }
}

// ============================
// 🎨 UI INTELIGENTE
// ============================
function updateResultUI(percentage) {
  const resultBox = document.querySelector(".result");

  if (percentage > 70) {
    resultBox.style.background = "#C8E6C9"; // verde fuerte
    resultBox.innerHTML = `
      🌳 Alta probabilidad de deforestación<br>
      <strong>${percentage}%</strong>
    `;
  } 
  else if (percentage > 30) {
    resultBox.style.background = "#FFF9C4"; // amarillo
    resultBox.innerHTML = `
      ⚠️ Zona en evaluación<br>
      <strong>${percentage}%</strong>
    `;
  } 
  else {
    resultBox.style.background = "#E8F5E9"; // verde suave
    resultBox.innerHTML = `
      ✅ Sin evidencia de deforestación<br>
      <strong>${percentage}%</strong>
    `;
  }
}