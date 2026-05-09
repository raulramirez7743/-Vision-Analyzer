/**
 * AWS Vision Analyzer - Frontend Logic
 * Este script maneja la interfaz de usuario, la carga de la imagen en base64
 * y la comunicación con AWS Lambda (vía Function URL o API Gateway).
 */

// ==========================================
// CONFIGURACIÓN (¡Importante para el Alumno!)
// ==========================================
// Pega aquí la URL de tu API Gateway o de tu Lambda Function URL.
// Ejemplo: "https://abcdef12345.lambda-url.us-east-1.on.aws/"
const LAMBDA_API_URL = "https://h76hhffrh1.execute-api.us-east-1.amazonaws.com/analyze"; 

// ==========================================
// Elementos del DOM
// ==========================================
const dropZone = document.getElementById('drop-zone');
const fileInput = document.getElementById('file-input');
const browseBtn = document.getElementById('browse-btn');
const previewContainer = document.getElementById('preview-container');
const imagePreview = document.getElementById('image-preview');
const removeImgBtn = document.getElementById('remove-img-btn');
const analyzeBtn = document.getElementById('analyze-btn');
const loader = document.getElementById('loader');
const resultsSection = document.getElementById('results-section');
const tagsContainer = document.getElementById('tags-container');

// Nuevos Elementos (Funciones Profesionales)
const themeToggle = document.getElementById('theme-toggle');
const copyBtn = document.getElementById('copy-btn');
const downloadBtn = document.getElementById('download-btn');
const resultsStats = document.getElementById('results-stats');
const historySection = document.getElementById('history-section');
const historyContainer = document.getElementById('history-container');
const clearHistoryBtn = document.getElementById('clear-history-btn');
const boundingBoxesContainer = document.getElementById('bounding-boxes-container');

let currentBase64Image = null;
let lastAnalysisResult = null; // Para poder exportarlo

// Cargar estado inicial
loadTheme();
loadHistory();

// ==========================================
// Eventos de Drag & Drop
// ==========================================
dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('dragover');
});

dropZone.addEventListener('dragleave', () => {
    dropZone.classList.remove('dragover');
});

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('dragover');
    if (e.dataTransfer.files.length > 0) {
        handleFile(e.dataTransfer.files[0]);
    }
});

// Eventos de click manual
browseBtn.addEventListener('click', () => fileInput.click());
fileInput.addEventListener('change', (e) => {
    if (e.target.files.length > 0) {
        handleFile(e.target.files[0]);
    }
});

// Quitar imagen
removeImgBtn.addEventListener('click', (e) => {
    e.stopPropagation(); // Evita que se abra el explorador de archivos
    resetUI();
});

// ==========================================
// Lógica Principal
// ==========================================

// 1. Procesar el archivo seleccionado
function handleFile(file) {
    // Validar tipo de archivo
    if (!file.type.match('image/jpeg') && !file.type.match('image/png')) {
        alert('Por favor, sube solo imágenes JPG o PNG.');
        return;
    }

    // Validar tamaño (máximo 5MB para Lambda API Gateway body)
    if (file.size > 5 * 1024 * 1024) {
        alert('La imagen es muy pesada. El tamaño máximo es 5MB.');
        return;
    }

    // Leer la imagen y convertir a base64
    const reader = new FileReader();
    reader.onload = (e) => {
        currentBase64Image = e.target.result;
        
        // Mostrar previsualización
        imagePreview.src = currentBase64Image;
        previewContainer.classList.remove('hidden');
        
        // Habilitar botón de analizar
        analyzeBtn.disabled = false;
        
        // Ocultar resultados previos si los hay
        resultsSection.classList.add('hidden');
    };
    reader.readAsDataURL(file);
}

// 2. Botón Analizar: Enviar a AWS
analyzeBtn.addEventListener('click', async () => {
    if (!currentBase64Image) return;

    if (LAMBDA_API_URL === "INSERTAR_AQUI_TU_LAMBDA_URL") {
        alert("¡ATENCIÓN! Debes configurar LAMBDA_API_URL en el archivo app.js con la URL de tu AWS Lambda.");
        return;
    }

    // UI: Mostrar Loader y deshabilitar botón
    analyzeBtn.disabled = true;
    loader.classList.remove('hidden');
    resultsSection.classList.add('hidden');

    try {
        // Petición HTTP al backend Serverless (AWS Lambda)
        const response = await fetch(LAMBDA_API_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                image: currentBase64Image
            })
        });

        if (!response.ok) {
            throw new Error(`Error en el servidor: ${response.status}`);
        }

        const data = await response.json();
        lastAnalysisResult = data.labels; // Guardamos en memoria
        
        // Renderizar etiquetas
        renderTags(data.labels);
        
        // Guardar en historial local
        saveToHistory(currentBase64Image, data.labels);

    } catch (error) {
        console.error("Error al conectar con AWS:", error);
        alert("Ocurrió un error al analizar la imagen. Revisa la consola o asegúrate de que tu Lambda URL sea correcta.");
    } finally {
        // UI: Ocultar Loader
        loader.classList.add('hidden');
        analyzeBtn.disabled = false;
    }
});

// 3. Renderizar resultados en pantalla
function renderTags(labels) {
    tagsContainer.innerHTML = ''; // Limpiar anteriores
    boundingBoxesContainer.innerHTML = ''; // Limpiar cajas anteriores
    let sumConfidence = 0;

    if (!labels || labels.length === 0) {
        tagsContainer.innerHTML = '<p>No se encontraron etiquetas reconocibles.</p>';
        resultsSection.classList.remove('hidden');
        return;
    }

    labels.forEach((label, index) => {
        sumConfidence += label.Confidence;
        // Crear un retraso para el efecto en cascada de las animaciones
        const delay = index * 0.1;
        
        const card = document.createElement('div');
        card.className = 'tag-card';
        card.style.animationDelay = `${delay}s`;
        
        // Definir color según el porcentaje de confianza
        let confColor = 'var(--primary-color)';
        if (label.Confidence > 95) confColor = 'var(--success)';
        else if (label.Confidence < 80) confColor = 'var(--danger)';

        card.innerHTML = `
            <div class="tag-name">${label.Name}</div>
            <div class="tag-conf" style="color: ${confColor}">
                ${label.Confidence}%
            </div>
        `;
        card.dataset.labelName = label.Name; // Guardar nombre para sincronizar hover
        tagsContainer.appendChild(card);

        // --- Dibujar Bounding Boxes (Rayos X) ---
        if (label.Instances && label.Instances.length > 0) {
            label.Instances.forEach(instance => {
                if (instance.BoundingBox) {
                    const box = instance.BoundingBox;
                    const boxEl = document.createElement('div');
                    boxEl.className = 'bounding-box';
                    // Calcular posición basada en % devuelto por AWS
                    boxEl.style.left = `${box.Left * 100}%`;
                    boxEl.style.top = `${box.Top * 100}%`;
                    boxEl.style.width = `${box.Width * 100}%`;
                    boxEl.style.height = `${box.Height * 100}%`;
                    
                    const labelEl = document.createElement('div');
                    labelEl.className = 'bounding-box-label';
                    labelEl.innerText = `${label.Name} (${label.Confidence.toFixed(0)}%)`;
                    boxEl.appendChild(labelEl);
                    
                    // Efectos de Hover sincronizados
                    boxEl.addEventListener('mouseenter', () => card.classList.add('active'));
                    boxEl.addEventListener('mouseleave', () => card.classList.remove('active'));
                    
                    card.addEventListener('mouseenter', () => boxEl.classList.add('active'));
                    card.addEventListener('mouseleave', () => boxEl.classList.remove('active'));

                    boundingBoxesContainer.appendChild(boxEl);
                }
            });
        }
    });

    // Actualizar Estadísticas
    const avgConf = (sumConfidence / labels.length).toFixed(1);
    resultsStats.innerText = `${labels.length} etiquetas (Promedio: ${avgConf}%)`;

    resultsSection.classList.remove('hidden');
}

// 4. Resetear la interfaz
function resetUI() {
    fileInput.value = '';
    currentBase64Image = null;
    imagePreview.src = '';
    previewContainer.classList.add('hidden');
    analyzeBtn.disabled = true;
    resultsSection.classList.add('hidden');
    tagsContainer.innerHTML = '';
    boundingBoxesContainer.innerHTML = '';
    lastAnalysisResult = null;
}

// ==========================================
// NUEVAS FUNCIONES PROFESIONALES
// ==========================================

// --- 1. Modo Oscuro / Claro ---
themeToggle.addEventListener('click', () => {
    document.body.classList.toggle('light-mode');
    const isLight = document.body.classList.contains('light-mode');
    themeToggle.innerHTML = isLight ? '<i class="fa-solid fa-sun"></i>' : '<i class="fa-solid fa-moon"></i>';
    localStorage.setItem('vision_theme', isLight ? 'light' : 'dark');
});

function loadTheme() {
    if (localStorage.getItem('vision_theme') === 'light') {
        document.body.classList.add('light-mode');
        themeToggle.innerHTML = '<i class="fa-solid fa-sun"></i>';
    }
}

// --- 2. Exportación de Datos ---
copyBtn.addEventListener('click', () => {
    if (!lastAnalysisResult) return;
    const textToCopy = lastAnalysisResult.map(l => `${l.Name}: ${l.Confidence}%`).join('\n');
    navigator.clipboard.writeText(textToCopy).then(() => {
        const originalText = copyBtn.innerHTML;
        copyBtn.innerHTML = '<i class="fa-solid fa-check"></i> Copiado';
        setTimeout(() => copyBtn.innerHTML = originalText, 2000);
    });
});

downloadBtn.addEventListener('click', () => {
    if (!lastAnalysisResult) return;
    const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(lastAnalysisResult, null, 2));
    const downloadAnchorNode = document.createElement('a');
    downloadAnchorNode.setAttribute("href", dataStr);
    downloadAnchorNode.setAttribute("download", "aws_vision_results.json");
    document.body.appendChild(downloadAnchorNode);
    downloadAnchorNode.click();
    downloadAnchorNode.remove();
});

// --- 3. Historial Local ---
function saveToHistory(imgBase64, labels) {
    if (!labels || labels.length === 0) return;
    
    // Crear un objeto de historial (guardamos un thumbnail para no saturar memoria)
    const historyItem = {
        id: Date.now(),
        image: imgBase64, // En producción se comprimiría, aquí usamos la original
        topLabel: labels[0].Name,
        time: new Date().toLocaleTimeString()
    };

    let history = JSON.parse(localStorage.getItem('vision_history') || '[]');
    history.unshift(historyItem); // Añadir al inicio
    if (history.length > 5) history.pop(); // Mantener solo los últimos 5
    
    localStorage.setItem('vision_history', JSON.stringify(history));
    loadHistory();
}

function loadHistory() {
    const history = JSON.parse(localStorage.getItem('vision_history') || '[]');
    
    if (history.length === 0) {
        historySection.classList.add('hidden');
        return;
    }

    historyContainer.innerHTML = '';
    history.forEach(item => {
        const card = document.createElement('div');
        card.className = 'history-card';
        card.innerHTML = `
            <img src="${item.image}" class="history-img" alt="Historial">
            <div class="tag-name" style="font-size:0.9rem">${item.topLabel}</div>
            <div class="history-time">${item.time}</div>
        `;
        historyContainer.appendChild(card);
    });

    historySection.classList.remove('hidden');
}

clearHistoryBtn.addEventListener('click', () => {
    localStorage.removeItem('vision_history');
    loadHistory();
});
