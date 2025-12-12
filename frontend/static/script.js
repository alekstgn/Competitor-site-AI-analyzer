// API базовый URL
const API_BASE = 'http://localhost:8000';

// Управление вкладками
document.querySelectorAll('.tab-button').forEach(button => {
    button.addEventListener('click', () => {
        const tabName = button.dataset.tab;
        
        // Убираем активный класс со всех вкладок и кнопок
        document.querySelectorAll('.tab-button').forEach(btn => btn.classList.remove('active'));
        document.querySelectorAll('.tab-content').forEach(content => content.classList.remove('active'));
        
        // Добавляем активный класс к выбранной вкладке и кнопке
        button.classList.add('active');
        document.getElementById(`${tabName}-tab`).classList.add('active');
    });
});

// Функция для отображения результата
function showResult(elementId, data, isError = false) {
    const resultElement = document.getElementById(elementId);
    resultElement.classList.add('show');
    
    if (isError) {
        resultElement.classList.add('error');
        resultElement.innerHTML = `<div class="result-content"><strong>Ошибка:</strong> ${data}</div>`;
        return;
    }
    
    resultElement.classList.remove('error');
    
    // Форматируем результат в зависимости от типа
    let html = '<div class="result-content">';
    
    if (data.analysis_type === 'text' || data.analysis_type === 'parse') {
        const result = data.result || data;
        
        html += `<div class="result-item">
            <h3>Резюме</h3>
            <p>${result.summary || 'Нет данных'}</p>
        </div>`;
        
        if (result.key_points && result.key_points.length > 0) {
            html += `<div class="result-item">
                <h3>Ключевые пункты</h3>
                <ul>${result.key_points.map(point => `<li>${point}</li>`).join('')}</ul>
            </div>`;
        }
        
        if (result.design_score !== undefined) {
            html += `<div class="result-item">
                <h3>Оценка дизайна: <span class="score">${result.design_score}/10</span></h3>
            </div>`;
        }
        
        if (result.animation_potential !== undefined) {
            html += `<div class="result-item">
                <h3>Потенциал анимации: <span class="score">${result.animation_potential}/10</span></h3>
            </div>`;
        }
        
        if (result.strengths && result.strengths.length > 0) {
            html += `<div class="result-item">
                <h3>Сильные стороны</h3>
                <ul>${result.strengths.map(s => `<li>${s}</li>`).join('')}</ul>
            </div>`;
        }
        
        if (result.recommendations && result.recommendations.length > 0) {
            html += `<div class="result-item">
                <h3>Рекомендации</h3>
                <ul>${result.recommendations.map(r => `<li>${r}</li>`).join('')}</ul>
            </div>`;
        }
    } else if (data.analysis_type === 'image') {
        const result = data.result || data;
        
        if (result.visual_style) {
            html += `<div class="result-item">
                <h3>Визуальный стиль</h3>
                <p>${result.visual_style}</p>
            </div>`;
        }
        
        if (result.color_palette && result.color_palette.length > 0) {
            html += `<div class="result-item">
                <h3>Цветовая палитра</h3>
                <ul>${result.color_palette.map(color => `<li>${color}</li>`).join('')}</ul>
            </div>`;
        }
        
        if (result.design_score !== undefined) {
            html += `<div class="result-item">
                <h3>Оценка дизайна: <span class="score">${result.design_score}/10</span></h3>
            </div>`;
        }
        
        if (result.animation_potential !== undefined) {
            html += `<div class="result-item">
                <h3>Потенциал анимации: <span class="score">${result.animation_potential}/10</span></h3>
            </div>`;
        }
        
        if (result.user_experience_score !== undefined) {
            html += `<div class="result-item">
                <h3>Оценка UX: <span class="score">${result.user_experience_score}/10</span></h3>
            </div>`;
        }
    }
    
    html += '</div>';
    resultElement.innerHTML = html;
}

// Функция для показа загрузки
function showLoading(elementId) {
    const resultElement = document.getElementById(elementId);
    resultElement.classList.add('show', 'loading');
    resultElement.innerHTML = '<div class="loader"></div><p>Анализ выполняется...</p>';
}

// Анализ текста
document.getElementById('text-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const text = document.getElementById('text-input').value;
    const competitorName = document.getElementById('competitor-name-text').value;
    
    if (!text.trim()) {
        alert('Пожалуйста, введите текст для анализа');
        return;
    }
    
    showLoading('text-result');
    
    try {
        const response = await fetch(`${API_BASE}/analyze_text`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                text: text,
                competitor_name: competitorName || null
            })
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Ошибка при анализе текста');
        }
        
        const data = await response.json();
        showResult('text-result', data);
    } catch (error) {
        showResult('text-result', error.message, true);
    }
});

// Анализ изображения
document.getElementById('image-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const imageUrl = document.getElementById('image-url').value;
    const imageFile = document.getElementById('image-file').files[0];
    const competitorName = document.getElementById('competitor-name-image').value;
    
    if (!imageUrl && !imageFile) {
        alert('Пожалуйста, укажите URL изображения или загрузите файл');
        return;
    }
    
    showLoading('image-result');
    
    try {
        const formData = new FormData();
        if (imageFile) {
            formData.append('file', imageFile);
        }
        if (imageUrl) {
            formData.append('image_url', imageUrl);
        }
        if (competitorName) {
            formData.append('competitor_name', competitorName);
        }
        
        const response = await fetch(`${API_BASE}/analyze_image`, {
            method: 'POST',
            body: formData
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Ошибка при анализе изображения');
        }
        
        const data = await response.json();
        showResult('image-result', data);
    } catch (error) {
        showResult('image-result', error.message, true);
    }
});

// Парсинг сайта
document.getElementById('parse-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const url = document.getElementById('parse-url').value;
    const competitorName = document.getElementById('competitor-name-parse').value;
    
    if (!url.trim()) {
        alert('Пожалуйста, введите URL сайта');
        return;
    }
    
    showLoading('parse-result');
    
    try {
        const response = await fetch(`${API_BASE}/parse_demo`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                url: url,
                competitor_name: competitorName || null
            })
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Ошибка при парсинге сайта');
        }
        
        const data = await response.json();
        showResult('parse-result', data);
    } catch (error) {
        showResult('parse-result', error.message, true);
    }
});

// Загрузка истории
async function loadHistory() {
    const resultElement = document.getElementById('history-result');
    resultElement.classList.add('show', 'loading');
    resultElement.innerHTML = '<div class="loader"></div><p>Загрузка истории...</p>';
    
    try {
        const response = await fetch(`${API_BASE}/history`);
        
        if (!response.ok) {
            throw new Error('Ошибка при загрузке истории');
        }
        
        const data = await response.json();
        
        if (data.history.length === 0) {
            resultElement.classList.remove('loading');
            resultElement.innerHTML = '<div class="result-content"><p>История пуста</p></div>';
            return;
        }
        
        let html = '<div class="result-content">';
        
        data.history.forEach(item => {
            const date = new Date(item.timestamp).toLocaleString('ru-RU');
            const typeLabels = {
                'text': '📝 Текст',
                'image': '🖼️ Изображение',
                'parse': '🌐 Парсинг'
            };
            
            html += `<div class="history-item">
                <div class="history-item-header">
                    <div>
                        <span class="history-item-title">${item.competitor_name || 'Без названия'}</span>
                        <span class="history-item-type">${typeLabels[item.analysis_type] || item.analysis_type}</span>
                    </div>
                    <div class="history-item-meta">${date}</div>
                </div>
                <div class="result-item">
                    <h3>Краткая информация</h3>
                    <p>Тип анализа: ${item.analysis_type}</p>
                    ${item.design_score !== undefined ? `<p>Оценка дизайна: ${item.design_score}/10</p>` : ''}
                    ${item.animation_potential !== undefined ? `<p>Потенциал анимации: ${item.animation_potential}/10</p>` : ''}
                </div>
            </div>`;
        });
        
        html += '</div>';
        resultElement.classList.remove('loading');
        resultElement.innerHTML = html;
    } catch (error) {
        resultElement.classList.remove('loading');
        resultElement.classList.add('error');
        resultElement.innerHTML = `<div class="result-content"><strong>Ошибка:</strong> ${error.message}</div>`;
    }
}

// Обновление истории
document.getElementById('refresh-history').addEventListener('click', loadHistory);

// Очистка истории
document.getElementById('clear-history').addEventListener('click', async () => {
    if (!confirm('Вы уверены, что хотите очистить историю?')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE}/history`, {
            method: 'DELETE'
        });
        
        if (!response.ok) {
            throw new Error('Ошибка при очистке истории');
        }
        
        loadHistory();
    } catch (error) {
        alert(`Ошибка: ${error.message}`);
    }
});

// Загружаем историю при открытии вкладки
document.querySelector('[data-tab="history"]').addEventListener('click', loadHistory);

