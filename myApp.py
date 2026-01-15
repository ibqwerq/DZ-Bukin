from flask import Flask, request, jsonify, render_template_string
import os
import socket

app = Flask(__name__)

# HTML шаблон для отображения
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>System Software - Страны и столицы</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background-color: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        h1 { color: #2c3e50; }
        .info { 
            background-color: #e8f4fc; 
            padding: 15px; 
            border-radius: 5px; 
            margin-bottom: 20px;
        }
        .section { margin-bottom: 30px; }
        input[type="text"] {
            padding: 10px;
            width: 300px;
            margin-right: 10px;
        }
        button {
            padding: 10px 20px;
            background-color: #3498db;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }
        button:hover { background-color: #2980b9; }
        .result { 
            margin-top: 20px; 
            padding: 15px;
            background-color: #d4edda;
            border-radius: 5px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🌍 Система "Страны и столицы"</h1>
        
        <div class="info">
            <h3>Информация о системе:</h3>
            <p><strong>Студент:</strong> {{ student_name }}</p>
            <p><strong>Хост (ноутбук/сервер):</strong> {{ hostname }}</p>
            <p><strong>Имя контейнера:</strong> {{ container_host }}</p>
        </div>

        <div class="section">
            <h2>Найти столицу по стране</h2>
            <form action="/get_capital" method="POST">
                <input type="text" name="country" placeholder="Введите страну (например, Россия)" required>
                <button type="submit">Найти столицу</button>
            </form>
            {% if capital_result %}
            <div class="result">
                <strong>Результат:</strong> {{ capital_result }}
            </div>
            {% endif %}
        </div>

        <div class="section">
            <h2>Найти страну по столице</h2>
            <form action="/get_country" method="POST">
                <input type="text" name="capital" placeholder="Введите столицу (например, Москва)" required>
                <button type="submit">Найти страну</button>
            </form>
            {% if country_result %}
            <div class="result">
                <strong>Результат:</strong> {{ country_result }}
            </div>
            {% endif %}
        </div>

        <div class="section">
            <h2>REST API Endpoints:</h2>
            <ul>
                <li><code>GET /api/capital/&lt;страна&gt;</code> - получить столицу</li>
                <li><code>GET /api/country/&lt;столица&gt;</code> - получить страну</li>
                <li><code>GET /api/health</code> - проверка здоровья</li>
                <li><code>GET /api/info</code> - информация о системе</li>
            </ul>
        </div>
    </div>
</body>
</html>
'''

# Импортируем логику из вашего файла
import sys
sys.path.append('/app')
from Capital_Country import countries_and_capitals, get_capital, get_country

@app.route('/')
def index():
    return render_template_string(
        HTML_TEMPLATE,
        student_name=os.getenv('STUDENT_NAME', 'Bukin Ivan'),
        hostname=os.getenv('HOSTNAME', socket.gethostname()),
        container_host=socket.gethostname(),
        capital_result=request.args.get('capital_result', ''),
        country_result=request.args.get('country_result', '')
    )

@app.route('/get_capital', methods=['POST'])
def find_capital():
    country = request.form.get('country', '').strip()
    capital = get_capital(country).capitalize()
    return render_template_string(
        HTML_TEMPLATE,
        student_name=os.getenv('STUDENT_NAME', 'Bukin Ivan'),
        hostname=os.getenv('HOSTNAME', socket.gethostname()),
        container_host=socket.gethostname(),
        capital_result=f"Столица {country.capitalize()}: {capital}",
        country_result=''
    )

@app.route('/get_country', methods=['POST'])
def find_country():
    capital = request.form.get('capital', '').strip()
    country = get_country(capital).capitalize()
    return render_template_string(
        HTML_TEMPLATE,
        student_name=os.getenv('STUDENT_NAME', 'Bukin Ivan'),
        hostname=os.getenv('HOSTNAME', socket.gethostname()),
        container_host=socket.gethostname(),
        capital_result='',
        country_result=f"Страна со столицей {capital.capitalize()}: {country}"
    )

# REST API Endpoints
@app.route('/api/capital/<country>')
def api_get_capital(country):
    return jsonify({
        'country': country,
        'capital': get_capital(country).capitalize()
    })

@app.route('/api/country/<capital>')
def api_get_country(capital):
    return jsonify({
        'capital': capital,
        'country': get_country(capital).capitalize()
    })

@app.route('/api/health')
def health_check():
    return jsonify({
        'status': 'healthy',
        'service': 'countries-capitals-service'
    })

@app.route('/api/info')
def system_info():
    return jsonify({
        'student': os.getenv('STUDENT_NAME', 'Bukin Ivan'),
        'hostname': os.getenv('HOSTNAME', socket.gethostname()),
        'container': socket.gethostname(),
        'endpoints': ['/', '/api/capital/<country>', '/api/country/<capital>', '/api/health']
    })

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))  
    app.run(host='0.0.0.0', port=port, debug=False)