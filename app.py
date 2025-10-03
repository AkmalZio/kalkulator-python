from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

# HTML template dengan CSS dan JavaScript
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Kalkulator Modern</title>
    <style>
        :root {
            --background: #667eea;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Arial, sans-serif;
        }

        body {
            background: #f9f9f9 ;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }

        .calculator {
            background: #ffffff;
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(21, 42, 82, 0.3);
            width: 100%;
            max-width: 320px;
            overflow: hidden;
        }

        .display {
            background: #152a52;
            color: white;
            padding: 30px 20px;
            text-align: right;
            min-height: 120px;
            display: flex;
            flex-direction: column;
            justify-content: flex-end;
        }

        .expression {
            font-size: 18px;
            color: #8da2c5;
            margin-bottom: 10px;
            min-height: 24px;
            word-wrap: break-word;
        }

        .result {
            font-size: 36px;
            font-weight: 300;
            color: white;
            word-wrap: break-word;
        }

        .buttons {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 1px;
            background: #e0e0e0;
        }

        .btn {
            border: none;
            padding: 20px;
            font-size: 20px;
            background: white;
            cursor: pointer;
            transition: all 0.2s ease;
            outline: none;
        }

        .btn:active {
            transform: scale(0.95);
            background: #f0f0f0;
        }

        .btn-number {
            background: #f8f9fa;
        }

        .btn-operator {
            background: #e9ecef;
            color: #152a52;
            font-weight: 500;
        }

        .btn-equals {
            background: #152a52;
            color: white;
            font-size: 24px;
        }

        .btn-clear {
            background: #dc3545;
            color: white;
        }

        .btn-zero {
            grid-column: span 2;
        }

        .btn:hover {
            background: #e9ecef;
        }

        .btn-equals:hover {
            background: #1e3a6d;
        }

        .btn-clear:hover {
            background: #c82333;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="calculator">
            <div class="display">
                <div class="expression" id="expression"></div>
                <div class="result" id="result">0</div>
            </div>
            <div class="buttons">
                <!-- Baris 1 -->
                <button class="btn btn-clear" onclick="clearAll()">C</button>
                <button class="btn btn-clear" onclick="clearEntry()">CE</button>
                <button class="btn btn-operator" onclick="appendToDisplay('(')">(</button>
                <button class="btn btn-operator" onclick="appendToDisplay(')')">)</button>
                
                <!-- Baris 2 - Angka 1,2,3 di atas -->
                <button class="btn btn-number" onclick="appendToDisplay('1')">1</button>
                <button class="btn btn-number" onclick="appendToDisplay('2')">2</button>
                <button class="btn btn-number" onclick="appendToDisplay('3')">3</button>
                <button class="btn btn-operator" onclick="appendToDisplay('+')">+</button>
                
                <!-- Baris 3 -->
                <button class="btn btn-number" onclick="appendToDisplay('4')">4</button>
                <button class="btn btn-number" onclick="appendToDisplay('5')">5</button>
                <button class="btn btn-number" onclick="appendToDisplay('6')">6</button>
                <button class="btn btn-operator" onclick="appendToDisplay('-')">−</button>
                
                <!-- Baris 4 -->
                <button class="btn btn-number" onclick="appendToDisplay('7')">7</button>
                <button class="btn btn-number" onclick="appendToDisplay('8')">8</button>
                <button class="btn btn-number" onclick="appendToDisplay('9')">9</button>
                <button class="btn btn-operator" onclick="appendToDisplay('*')">×</button>
                
                <!-- Baris 5 -->
                <button class="btn btn-number btn-zero" onclick="appendToDisplay('0')">0</button>
                <button class="btn btn-number" onclick="appendToDisplay('.')">.</button>
                <button class="btn btn-operator" onclick="appendToDisplay('/')">÷</button>
                <button class="btn btn-equals" onclick="calculate()">=</button>
            </div>
        </div>
    </div>

    <script>
        let currentExpression = '';
        let currentResult = '0';

        function updateDisplay() {
            document.getElementById('expression').textContent = currentExpression;
            document.getElementById('result').textContent = currentResult;
        }

        function appendToDisplay(value) {
            if (currentResult !== '0' && !isNaN(currentResult)) {
                currentExpression = currentResult + value;
                currentResult = '0';
            } else {
                currentExpression += value;
            }
            updateDisplay();
        }

        function clearAll() {
            currentExpression = '';
            currentResult = '0';
            updateDisplay();
        }

        function clearEntry() {
            currentResult = '0';
            updateDisplay();
        }

        async function calculate() {
            if (!currentExpression) return;

            try {
                const response = await fetch('/calculate', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        expression: currentExpression
                    })
                });

                const data = await response.json();

                if (data.error) {
                    currentResult = 'Error';
                } else {
                    currentResult = data.result.toString();
                }
                
                currentExpression = '';
                updateDisplay();

            } catch (error) {
                currentResult = 'Error';
                currentExpression = '';
                updateDisplay();
            }
        }

        // Keyboard support
        document.addEventListener('keydown', function(event) {
            const key = event.key;
            
            if (key >= '0' && key <= '9') {
                appendToDisplay(key);
            } else if (['+', '-', '*', '/', '.', '(', ')'].includes(key)) {
                appendToDisplay(key);
            } else if (key === 'Enter' || key === '=') {
                calculate();
            } else if (key === 'Escape' || key === 'Delete') {
                clearAll();
            } else if (key === 'Backspace') {
                clearEntry();
            }
        });

        // Initialize display
        updateDisplay();
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        expression = data.get('expression', '')
        
        # Validasi input untuk keamanan
        allowed_chars = set('0123456789+-*/.() ')
        if not all(c in allowed_chars for c in expression):
            return jsonify({'error': 'Karakter tidak valid'})
        
        # Evaluasi ekspresi matematika
        result = eval(expression)
        
        # Format hasil
        if isinstance(result, float):
            if result.is_integer():
                result = int(result)
            else:
                result = round(result, 10)  # Batasi desimal
        
        return jsonify({'result': result})
    
    except ZeroDivisionError:
        return jsonify({'error': 'Tidak bisa membagi dengan nol'})
    except Exception as e:
        return jsonify({'error': 'Ekspresi tidak valid'})

if __name__ == '__main__':
    app.run(debug=True)