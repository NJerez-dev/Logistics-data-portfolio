// =============================================================
//  Edita aquí: agrega tus fotos en assets/photos/ y rellena
//  la lista de slides. Cada slide puede tener foto, fecha y
//  mensaje. Si dejas `src` vacío se mostrará un placeholder.
// =============================================================
const slides = [
  {
    src: "assets/photos/01.jpg",
    date: "El día que te conocí",
    caption: "Y todo empezó con una sonrisa que no he podido olvidar."
  },
  {
    src: "assets/photos/02.jpg",
    date: "Nuestra primera cita",
    caption: "Recuerdo cada detalle: tu risa, tu mirada, el tiempo que se detuvo."
  },
  {
    src: "assets/photos/03.jpg",
    date: "Un viaje juntos",
    caption: "Contigo cualquier lugar se siente como en casa."
  },
  {
    src: "assets/photos/04.jpg",
    date: "Días normales que se vuelven mágicos",
    caption: "Porque incluso lo simple, contigo, es extraordinario."
  },
  {
    src: "assets/photos/05.jpg",
    date: "Hoy",
    caption: "Gracias por un año más a tu lado. Te amo. ❤"
  }
];

const AUTOPLAY_MS = 6000;

// -------------------------------------------------------------
const stage = document.getElementById("stage");
const dotsWrap = document.getElementById("dots");
const currentEl = document.getElementById("current");
const totalEl = document.getElementById("total");
const progressBar = document.getElementById("progressBar");
const prevBtn = document.querySelector(".nav.prev");
const nextBtn = document.querySelector(".nav.next");
const musicBtn = document.getElementById("musicToggle");
const audio = document.getElementById("bgMusic");

let index = 0;
let timer = null;
let progressStart = 0;
let progressRaf = null;

function buildSlides() {
  stage.innerHTML = "";
  dotsWrap.innerHTML = "";
  slides.forEach((s, i) => {
    const el = document.createElement("div");
    el.className = "slide" + (i === 0 ? " active" : "");
    el.setAttribute("role", "group");
    el.setAttribute("aria-roledescription", "slide");
    el.setAttribute("aria-label", `${i + 1} de ${slides.length}`);

    const media = document.createElement("div");
    media.style.width = "100%";
    media.style.height = "100%";

    if (s.src) {
      const img = document.createElement("img");
      img.src = s.src;
      img.alt = s.caption || `Foto ${i + 1}`;
      img.loading = i === 0 ? "eager" : "lazy";
      img.onerror = () => {
        media.innerHTML = `<div class="placeholder"><span>♡</span>Coloca tu foto en<br><code>${s.src}</code></div>`;
      };
      media.appendChild(img);
    } else {
      media.innerHTML = `<div class="placeholder"><span>♡</span>Slide ${i + 1}</div>`;
    }
    el.appendChild(media);

    if (s.caption || s.date) {
      const cap = document.createElement("div");
      cap.className = "caption";
      cap.innerHTML =
        (s.date ? `<span class="date">${s.date}</span>` : "") +
        (s.caption || "");
      el.appendChild(cap);
    }
    stage.appendChild(el);

    const dot = document.createElement("button");
    dot.className = "dot" + (i === 0 ? " active" : "");
    dot.setAttribute("role", "tab");
    dot.setAttribute("aria-label", `Ir a la foto ${i + 1}`);
    dot.addEventListener("click", () => goTo(i));
    dotsWrap.appendChild(dot);
  });
  totalEl.textContent = slides.length;
}

function goTo(i) {
  const slideEls = stage.querySelectorAll(".slide");
  const dotEls = dotsWrap.querySelectorAll(".dot");
  slideEls[index].classList.remove("active");
  dotEls[index].classList.remove("active");
  index = (i + slides.length) % slides.length;
  slideEls[index].classList.add("active");
  dotEls[index].classList.add("active");
  currentEl.textContent = index + 1;
  restartAutoplay();
}

function next() { goTo(index + 1); }
function prev() { goTo(index - 1); }

function tickProgress(ts) {
  if (!progressStart) progressStart = ts;
  const elapsed = ts - progressStart;
  const pct = Math.min(100, (elapsed / AUTOPLAY_MS) * 100);
  progressBar.style.width = pct + "%";
  if (pct < 100) {
    progressRaf = requestAnimationFrame(tickProgress);
  }
}

function restartAutoplay() {
  clearInterval(timer);
  cancelAnimationFrame(progressRaf);
  progressStart = 0;
  progressBar.style.width = "0%";
  progressRaf = requestAnimationFrame(tickProgress);
  timer = setInterval(next, AUTOPLAY_MS);
}

// Controls
prevBtn.addEventListener("click", prev);
nextBtn.addEventListener("click", next);

document.addEventListener("keydown", (e) => {
  if (e.key === "ArrowLeft") prev();
  else if (e.key === "ArrowRight") next();
  else if (e.key === " ") { e.preventDefault(); toggleMusic(); }
});

// Touch swipe
let touchStartX = 0;
stage.addEventListener("touchstart", (e) => {
  touchStartX = e.changedTouches[0].clientX;
}, { passive: true });
stage.addEventListener("touchend", (e) => {
  const dx = e.changedTouches[0].clientX - touchStartX;
  if (Math.abs(dx) > 40) (dx < 0 ? next : prev)();
}, { passive: true });

// Pause autoplay on hover (desktop)
stage.addEventListener("mouseenter", () => clearInterval(timer));
stage.addEventListener("mouseleave", () => restartAutoplay());

// Music
function toggleMusic() {
  if (audio.paused) {
    audio.play().then(() => {
      musicBtn.classList.add("playing");
      musicBtn.setAttribute("aria-label", "Pausar música");
    }).catch(() => {
      // Autoplay blocked; user gesture required — ignore silently
    });
  } else {
    audio.pause();
    musicBtn.classList.remove("playing");
    musicBtn.setAttribute("aria-label", "Reproducir música");
  }
}
musicBtn.addEventListener("click", toggleMusic);

// Floating hearts background
function spawnHearts(n = 18) {
  const wrap = document.querySelector(".hearts");
  const glyphs = ["♥", "♡", "❤"];
  const colors = ["#f48fb1", "#f06292", "#ec407a", "#ffb3c1", "#e91e63"];
  for (let i = 0; i < n; i++) {
    const h = document.createElement("span");
    h.textContent = glyphs[Math.floor(Math.random() * glyphs.length)];
    h.style.left = Math.random() * 100 + "vw";
    h.style.setProperty("--size", 14 + Math.random() * 22 + "px");
    h.style.setProperty("--color", colors[Math.floor(Math.random() * colors.length)]);
    h.style.setProperty("--dur", 10 + Math.random() * 12 + "s");
    h.style.setProperty("--delay", Math.random() * 12 + "s");
    h.style.setProperty("--drift", (Math.random() * 80 - 40) + "px");
    wrap.appendChild(h);
  }
}

// Init
buildSlides();
spawnHearts();
restartAutoplay();
