document.addEventListener('DOMContentLoaded', function() {
    const button = document.querySelector('.input-section button');
    const textarea = document.querySelector('.input-section textarea');
    const resultSpan = document.querySelector('.result-value');

    if (button && textarea && resultSpan) {
        button.addEventListener('click', async function() {
            const text = textarea.value.trim();
            if (!text) {
                resultSpan.textContent = 'Please enter some news text.';
                return;
            }
            resultSpan.textContent = 'Checking...';
            try {
                const response = await fetch('http://127.0.0.1:8000/predict', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ text })
                });
                const data = await response.json();
                resultSpan.textContent = data.prediction;
            } catch (err) {
                resultSpan.textContent = 'Error: Could not connect to backend.';
            }
        });

        textarea.addEventListener('input', function() {
            resultSpan.textContent = 'Awaiting input...';
        });
    }
});
