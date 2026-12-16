let visitedScenes = [];

document.addEventListener("DOMContentLoaded", () => {

    const restartBtn = document.getElementById("restart-btn");

    restartBtn.addEventListener("click", () => {
        visitedScenes = [];
        localStorage.removeItem("visitedScenes");
        loadScene("start");
    });

    const savedScenes = localStorage.getItem("visitedScenes");

    if (savedScenes) {
        visitedScenes = JSON.parse(savedScenes);
    }

    loadScene("start");
});

async function loadScene(sceneId) {
    try {
        const response = await fetch(`/scene/${sceneId}`);

        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }

        const scene = await response.json();

        const textDiv = document.getElementById("text");
        const choicesDiv = document.getElementById("choices");
        const sceneCount = document.getElementById("scene-count");

        if (!visitedScenes.includes(sceneId)) {
            visitedScenes.push(sceneId);
        }

        sceneCount.textContent = visitedScenes.length;

        textDiv.textContent = scene.text;

        choicesDiv.innerHTML = "";

        for (const [choiceText, destination] of Object.entries(scene.choices)) {
            const button = document.createElement("button");

            button.className = "choice-btn";
            button.textContent = choiceText;

            button.onclick = () => loadScene(destination);

            choicesDiv.appendChild(button);
        }
    }
    catch (error) {
        console.error(error);
    }
}
