/* Shooting-star subheading line: injects a decorative gold line under
   each eligible h2 and travels it once on first scroll into view
   (about 1.4s), then it rests faint. Reduced-motion visitors and
   no-IntersectionObserver browsers see only the faint resting rule.
   Eligible: h2 inside <main>, except screen-reader-only headings and
   headings inside forms or dialogs (tool surfaces stay calm). */
(function(){
"use strict";
var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
var DURATION = 1400;
var heads = Array.prototype.slice.call(document.querySelectorAll("main h2")).filter(function(h){
  return !h.classList.contains("sr-only") && !h.closest("form") && !h.closest("[role='dialog']");
});
var lines = heads.map(function(h){
  var wrap = document.createElement("div");
  wrap.className = "star-head";
  h.parentNode.insertBefore(wrap, h);
  wrap.appendChild(h);
  var line = document.createElement("div");
  line.className = "star-line";
  line.setAttribute("aria-hidden","true");
  line.innerHTML = '<span class="trail"></span><span class="head"></span>';
  wrap.appendChild(line);
  return line;
});
function setProgress(line,p){
  line.style.setProperty("--p", p.toFixed(4));
  line.style.setProperty("--head", (p > 0 && p < 1) ? "1" : "0");
  line.style.setProperty("--trail", p >= 1 ? "0.18" : "1");
}
function ease(t){ return 1 - Math.pow(1 - t, 3); }
function play(line){
  if (reduced) { setProgress(line,0); return; }
  var start = null;
  function frame(now){
    if (start === null) start = now;
    var t = Math.min((now - start) / DURATION, 1);
    setProgress(line, ease(t));
    if (t < 1) requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
}
if (!reduced && "IntersectionObserver" in window) {
  var io = new IntersectionObserver(function(entries){
    entries.forEach(function(e){
      if (e.isIntersecting) { play(e.target); io.unobserve(e.target); }
    });
  }, {threshold:.8});
  lines.forEach(function(l){ io.observe(l); });
}
})();
