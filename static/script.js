async function getQuote() {
    let mood = document.getElementById("moodInput").value;

    let response = await fetch("/get_quote", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ mood: mood })
    });

    let data = await response.json();

    // Quote fade-in animation
    let box = document.getElementById("quoteBox");
    box.classList.remove("show"); // remove previous animation
    setTimeout(() => {
        box.innerText = data.quote;
        box.classList.add("show"); // animation reapply
    }, 100);

    // background changed based on mood
    let container = document.querySelector(".container");
    if (mood === "happy") {
        container.style.background = "linear-gradient(to right, #f6d365, #fda085)";
    } else if (mood === "sad") {
        container.style.background = "linear-gradient(to right, #89f7fe, #66a6ff)";
    } else if (mood === "stressed") {
        container.style.background = "linear-gradient(to right, #d4fc79, #96e6a1)";
    } else if (mood === "angry") {
        container.style.background = "linear-gradient(to right, #ff758c, #ff7eb3)";
    } else if (mood === "motivated") {
        container.style.background = "linear-gradient(to right, #00c6ff, #0072ff)";
    } else {
        container.style.background = "linear-gradient(to right, #6dd5ed, #2193b0)";
    }
}
