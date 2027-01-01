const form = document.querySelector("#chat-form");
const prompt = document.querySelector("#prompt");
const response = document.querySelector(".response");
const copy = document.querySelector("#response-copy");
const themeToggle = document.querySelector(".theme-toggle");
const motionToggle = document.querySelector(".motion-toggle");
const deepThink = document.querySelector(".tool");

themeToggle.addEventListener("click", () => {
  const light = document.body.classList.toggle("light-mode");
  themeToggle.setAttribute("aria-pressed", String(light));
  themeToggle.textContent = light ? "Dark mode" : "Light mode";
});

function startBackground(canvas) {
  const context = canvas.getContext("2d");
  if (!context) return;

  // The browser interpolates this soft color field up to the viewport size.
  const { width, height } = canvas;
  const image = context.createImageData(width, height);
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  let paused = false;
  let frame;
  let lastTime;
  let time = 0;

  function draw() {
    const { sin, cos } = Math;
    for (let row = 0; row < height; row++) {
      const y = row / height;
      const drift = .13 * sin(6 * y + .79 * time);
      for (let col = 0; col < width; col++) {
        const x = col / width + drift;
        // Bend the current at different depths so crests spread and dissolve.
        const depth = y + .12 * sin(5 * x - 1.4 * time + 3 * y)
          + .045 * sin(11 * x + 5 * y - 1.91 * time);
        const swell = cos(10 * depth + 3 * x - .63 * time);
        const ripple = sin(17 * depth - 6 * x + 1.17 * time);
        const light = sin(7 * x + 4 * y - 1.08 * time);
        const glint = cos(34 * depth + 4 * ripple - 2.3 * time);
        const density = Math.max(0, .43 + .29 * swell + .12 * ripple + .26 * light - .085 * glint);
        const i = (row * width + col) * 4;
        image.data[i] = 92;
        image.data[i + 1] = 139 + 14 * ripple;
        image.data[i + 2] = 218;
        image.data[i + 3] = 138 * density * (.55 + Math.abs(y - .5));
      }
    }
    context.putImageData(image, 0, 0);
  }

  function animate(now) {
    time += Math.max(0, Math.min(now - lastTime, 50)) / 2000;
    lastTime = now;
    draw();
    frame = requestAnimationFrame(animate);
  }

  function updatePlayback() {
    cancelAnimationFrame(frame);
    if (paused || reduced.matches || document.hidden) return;
    lastTime = performance.now();
    frame = requestAnimationFrame(animate);
  }

  motionToggle.addEventListener("click", () => {
    paused = !paused;
    motionToggle.textContent = paused ? "Play background" : "Pause background";
    updatePlayback();
  });
  reduced.addEventListener("change", updatePlayback);
  document.addEventListener("visibilitychange", updatePlayback);
  draw();
  updatePlayback();
}

startBackground(document.querySelector(".chat-backdrop canvas"));

deepThink.addEventListener("click", () => {
  deepThink.setAttribute("aria-pressed", String(deepThink.getAttribute("aria-pressed") === "false"));
});

for (const suggestion of document.querySelectorAll(".suggestions button")) {
  suggestion.addEventListener("click", () => {
    prompt.value = suggestion.textContent;
    prompt.focus();
  });
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const message = prompt.value.trim();
  if (!message) return;
  response.classList.add("visible");
  copy.textContent = 'I’m ready to explore "' + message + '". Connect your sources to ground this answer.';
});
