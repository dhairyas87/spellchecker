function checkSpelling() {
    let text = document.getElementById("inputText").value;

    fetch("/check", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ text: text })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("outputText").innerText = data.corrected;

        let list = document.getElementById("mistakes");
        list.innerHTML = "";

        data.corrections.forEach(item => {
            let li = document.createElement("li");
            li.innerText = item.word + " → " + item.suggestion;
            list.appendChild(li);
        });
    });
}
