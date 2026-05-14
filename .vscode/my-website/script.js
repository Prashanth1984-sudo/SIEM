document.addEventListener("DOMContentLoaded", function () {
    const animationContainer = document.getElementById("lottie-container");

    lottie.loadAnimation({
        container: animationContainer,
        renderer: "svg",
        loop: true,
        autoplay: true,
        path: "assets/animation.json"  // Replace with actual Lottie JSON file path
    });
});
