document.getElementById('sendButton').addEventListener('click', askAI);
document.getElementById('sendButton').addEventListener('keypress', function(event){
    if (event.key === 'Enter') {
        if(!event.shiftKey){
            event.preventDefault();
        askAI();
        }

    }
});

async function askAI() {
 const promptInput = document.getElementById('promptInput');
 const outputDiv = document.getElementById('output');
 const prompt = promptInput.value;
 

 if (!prompt.trim()) {
    outputDiv.innerHTML = "<p class= 'error'>Por favor, digiter uma pergunta!</p>"
    return;

 }

 outputDiv.innerHTML = "<p class='loading'> O Gemini está processando...</p>";
 document.getElementById('sendButton').disable = true;

 const url = 'http://127.0.0.1:5000/ask_gemini';

 try{
    const response = await fetch (url, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',

        },
        body: JSON.stringify({ prompt: prompt })



    });
    const data = await response.json();

    if (response.ok) {
        outputDiv.innerHTML = `<p><strong>Resposta do Gemini:</strong></p>${data.response}`;
        

    } else {
        outputDiv.innerHTML = `<p class= 'error'>Erro do sistema: ${data.error|| 'Erro desconhecido'}</p>`;



    }
 } catch (error) {
    outputDiv.innerHTML = `<p class= 'error'>Erro de conexão: Verifique se o servidor Flask está ativo.</p>`;
    console.error('Erro de rede:',error);
 } finally {
    document.getElementById('sendButton').disabled = false;

 }

 


}