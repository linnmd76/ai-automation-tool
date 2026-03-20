const useCaseEl = document.getElementById('useCase');
const toneEl = document.getElementById('tone');
const userInputEl = document.getElementById('userInput');
const generateBtn = document.getElementById('generateBtn');
const outputText = document.getElementById('outputText');
const statusText = document.getElementById('statusText');

generateBtn.addEventListener('click', async () => {
  statusText.textContent = 'Generating...';
  try {
    const res = await fetch('/api/generate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        use_case: useCaseEl.value,
        tone: toneEl.value,
        user_input: userInputEl.value,
      })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || 'Generation failed.');
    outputText.textContent = data.output;
    statusText.textContent = 'Done';
  } catch (error) {
    outputText.textContent = `Error: ${error.message}`;
    statusText.textContent = 'Error';
  }
});
