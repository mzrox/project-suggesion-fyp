const API_URL = 'http://localhost:8002';

async function getSuggestions() {
    const interests = document.getElementById('interests').value.trim();
    const numSuggestions = parseInt(document.getElementById('numSuggestions').value);
    const suggestBtn = document.getElementById('suggestBtn');
    const loading = document.getElementById('loading');
    const results = document.getElementById('results');
    const error = document.getElementById('error');
    const suggestionsList = document.getElementById('suggestionsList');

    // Validate input
    if (!interests) {
        showError('Please enter your interests');
        return;
    }

    // Hide previous results and errors
    results.classList.add('hidden');
    error.classList.add('hidden');

    // Show loading
    loading.classList.remove('hidden');
    suggestBtn.disabled = true;

    try {
        const response = await fetch(`${API_URL}/suggest`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                interests: interests,
                num_suggestions: numSuggestions
            })
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || 'Failed to get suggestions');
        }

        const data = await response.json();
        displaySuggestions(data.suggestions);

    } catch (err) {
        showError(`Error: ${err.message}`);
    } finally {
        loading.classList.add('hidden');
        suggestBtn.disabled = false;
    }
}

function displaySuggestions(suggestions) {
    const suggestionsList = document.getElementById('suggestionsList');
    const results = document.getElementById('results');

    suggestionsList.innerHTML = '';

    suggestions.forEach((suggestion, index) => {
        const card = document.createElement('div');
        card.className = 'suggestion-card';
        card.innerHTML = `
            <h3>${index + 1}. ${suggestion.title}</h3>
            <p><strong>MVP Summary:</strong> ${suggestion.mvp_summary}</p>
        `;
        suggestionsList.appendChild(card);
    });

    results.classList.remove('hidden');
}

function showError(message) {
    const error = document.getElementById('error');
    error.textContent = message;
    error.classList.remove('hidden');
}

// Allow Enter key to submit (Ctrl+Enter or Cmd+Enter)
document.getElementById('interests').addEventListener('keydown', function(e) {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        getSuggestions();
    }
});

