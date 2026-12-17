
const cameraFeed = document.getElementById("cameraFeed");
const startBtn = document.getElementById("startBtn");
const stopBtn = document.getElementById("stopBtn");
const textDisplay = document.getElementById("textDisplay");

let predictionTimer = null;

startBtn.addEventListener("click", startCamera);
stopBtn.addEventListener("click", stopCamera);

function startCamera() {
    cameraFeed.src = "/video_feed";

    textDisplay.innerText = "Camera started. Show your hand!";

    if (predictionTimer) {
        clearInterval(predictionTimer);
    }

    predictionTimer = setInterval(async () => {
        try {
            const response = await fetch("/prediction");
            const data = await response.json();

            textDisplay.innerText = data.prediction;
        } catch (error) {
            console.error("Prediction error:", error);
        }
    }, 500);
}

function stopCamera() {
    cameraFeed.src = "";

    if (predictionTimer) {
        clearInterval(predictionTimer);
        predictionTimer = null;
    }

    textDisplay.innerText = "Camera stopped.";
}
