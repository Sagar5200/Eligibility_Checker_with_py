// script.js (Save this in the 'static' folder)
document.addEventListener('DOMContentLoaded', () => {
    // 1. Get DOM elements
    const incomeInput = document.getElementById('income-input');
    const creditInput = document.getElementById('credit-input');
    const checkButton = document.getElementById('check-btn');
    const resultMessage = document.getElementById('result-message');
    const restartButton = document.getElementById('restart-btn');

    // Function to check eligibility by calling the Flask server
    const checkEligibility = async () => {
        // Prepare data to send to the server
        const dataToSend = {
            income: incomeInput.value,
            credit: creditInput.value
        };

        try {
            // Send a POST request to the '/check' route in your Flask app
            const response = await fetch('/check', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(dataToSend) // Convert JS object to JSON string
            });

            const result = await response.json(); // Get the JSON response from Flask

            // Clear previous results
            resultMessage.className = 'alert mt-4';

            if (result.eligible) {
                // ✅ ELIGIBLE: Use Bootstrap's alert-success class
                resultMessage.classList.add('alert-success');
                resultMessage.innerHTML = result.message;
            } else {
                // ❌ NOT ELIGIBLE: Use Bootstrap's alert-danger class
                resultMessage.classList.add('alert-danger');
                const feedback = result.missing.join(', ');
                resultMessage.innerHTML =
                    `❌ **NOT ELIGIBLE.** Missing requirement(s): ${feedback}.`;
            }

            // Show the result and restart options
            resultMessage.classList.remove('hidden');
            checkButton.classList.add('hidden');
            restartButton.classList.remove('hidden');

        } catch (error) {
            console.error('Error during eligibility check:', error);

            // Handle fatal error with Bootstrap danger style
            resultMessage.className = 'alert mt-4 alert-danger';
            resultMessage.innerHTML = 'An error occurred while checking eligibility. Please check the server connection.';
            resultMessage.classList.remove('hidden');

            checkButton.classList.remove('hidden');
            restartButton.classList.add('hidden');
        }
    };

    // Function to reset the form for a new application (remains the same)
    const restartApplication = () => {
        incomeInput.value = 'no';
        creditInput.value = 'no';
        resultMessage.classList.add('hidden');
        restartButton.classList.add('hidden');
        checkButton.classList.remove('hidden');
        console.log("New application started.");
    };

    // 2. Attach Event Listeners
    checkButton.addEventListener('click', checkEligibility);
    restartButton.addEventListener('click', restartApplication);

    // Initial setup
    restartApplication();
});