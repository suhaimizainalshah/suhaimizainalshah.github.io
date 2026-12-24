/* A real night sky, right now, drawn faintly behind the title: London's when it is dark in London, and Singapore's when it is
   dark there instead (where the practice's founder is from). If it is light in both, the city closer to dark is shown.
   No visitor location is asked for, and nothing is sent anywhere.
   Star positions: d3-celestial (c) 2015 Olaf Frohn, BSD 3-Clause licence. Low-precision formulas, accurate to about a degree. */
(function () {
  var SKY = window.SKY, el = document.querySelector('.f-sky'), note = document.getElementById('sky-note');
  if (!SKY || !el) return;
  var CITIES = [{ name: 'London', lat: 51.5072, lon: -0.1276, tz: 'Europe/London' }, { name: 'Singapore', lat: 1.3521, lon: 103.8198, tz: 'Asia/Singapore' }];
  var LAT = CITIES[0].lat, LON = CITIES[0].lon, R = Math.PI / 180, W = 1600, H = 900;
  var CX = W * 0.68, CY = H * 0.16, SCALE = W * 0.47;          // the zenith sits upper right; the horizon lies well beyond the frame
  var REDUCED = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // Malay names for a few well-known star patterns, confirmed by a native speaker (December 2026).
  // Bintang Biduk is strictly an asterism: the seven brightest stars of Ursa Major, the Big Dipper.
  // Each pattern is found by one of its stars: Alnilam (the middle of Orion's belt), Antares (Scorpius) and Dubhe (the Big Dipper).
  var MALAY = [
    { star: 'Alnilam', text: 'Orion, known in Malay as Belantik or Waluku, with its belt, Bintang Tiga' },
    { star: 'Antares', text: 'Scorpius, known in Malay as Bintang Kala' },
    { star: 'Dubhe', text: 'the Big Dipper, known in Malay as Bintang Biduk' }
  ];
  MALAY.forEach(function (m) { for (var k in SKY.n) if (SKY.n[k][0] === m.star) m.i = +k; });

  function days(t) { return t / 86400000 + 2440587.5 - 2451545.0; }
  function lst(d) { return ((280.46061837 + 360.98564736629 * d + LON) % 360 + 360) % 360; }
  function altaz(ra, dec, L) {
    var h = (L - ra) * R, d = dec * R, p = LAT * R;
    var alt = Math.asin(Math.sin(p) * Math.sin(d) + Math.cos(p) * Math.cos(d) * Math.cos(h));
    var az = Math.atan2(-Math.sin(h), Math.tan(d) * Math.cos(p) - Math.sin(p) * Math.cos(h));
    return [alt / R, (az / R + 360) % 360];
  }
  // looking up at the sky with north at the top, east is on the left (stereographic, centred on the zenith)
  function xy(alt, az) {
    var r = SCALE * 2 * Math.tan((90 - alt) * R / 2) / 2;
    return [CX - r * Math.sin(az * R), CY - r * Math.cos(az * R)];
  }
  function sun(d) {                                             // the Sun's position, to about a degree
    var g = (357.529 + 0.98560028 * d) * R, q = 280.459 + 0.98564736 * d;
    var l = (q + 1.915 * Math.sin(g) + 0.020 * Math.sin(2 * g)) * R, e = (23.439 - 0.00000036 * d) * R;
    return [(Math.atan2(Math.cos(e) * Math.sin(l), Math.cos(l)) / R + 360) % 360, Math.asin(Math.sin(e) * Math.sin(l)) / R];
  }

  // how dark it is in a city: the Sun's altitude there, in degrees (below -6 is dark enough for the brighter stars)
  function sunAlt(city, d) { var sp = sun(d); LAT = city.lat; LON = city.lon; return altaz(sp[0], sp[1], lst(d))[0]; }
  var forced = null;                                            // a city the visitor chose with the button, for this visit only
  function choose(d) {
    var a = sunAlt(CITIES[0], d), b = sunAlt(CITIES[1], d);
    if (forced) { var i = forced === 'London' ? 0 : 1; return { city: CITIES[i], dark: (i ? b : a) < -6, other: CITIES[1 - i], chosen: true }; }
    if (a < -6) return { city: CITIES[0], dark: true, other: CITIES[1] };
    if (b < -6) return { city: CITIES[1], dark: true, other: CITIES[0] };
    return a <= b ? { city: CITIES[0], dark: false, other: CITIES[1] } : { city: CITIES[1], dark: false, other: CITIES[0] };
  }

  function draw(at) {
    var now = at || Date.now(), d = days(now), pick = choose(d);
    LAT = pick.city.lat; LON = pick.city.lon;
    var L = lst(d), out = [], best = null;
    SKY.l.forEach(function (seg) {
      var pts = seg.map(function (p) { var a = altaz(p[0], p[1], L); return a[0] > -5 ? xy(a[0], a[1]) : null; });
      for (var i = 1; i < pts.length; i++) if (pts[i - 1] && pts[i])
        out.push('<line x1="' + pts[i - 1][0].toFixed(1) + '" y1="' + pts[i - 1][1].toFixed(1) + '" x2="' + pts[i][0].toFixed(1) + '" y2="' + pts[i][1].toFixed(1) + '"/>');
    });
    var tw = 0;
    SKY.s.forEach(function (s, i) {
      var a = altaz(s[0], s[1], L); if (a[0] < 0) return;
      var p = xy(a[0], a[1]), r = Math.max(0.9, 3.4 - s[2] * 0.62);
      var bright = s[2] < 1.6, cls = bright ? 'g' : 'n';
      if (bright && !REDUCED && tw < 8) { cls += ' tw'; tw++; }
      out.push('<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + r.toFixed(2) + '" class="' + cls + '" style="--d:' + ((i * 0.37) % 4).toFixed(2) + 's"/>');
      if (SKY.n[i] && (!best || s[2] < best.m)) best = { m: s[2], name: SKY.n[i][0], con: SKY.n[i][1] };
    });
    el.innerHTML = out.join('');
    el.setAttribute('data-city', pick.city.name);
    if (note && best) {
      var t = new Intl.DateTimeFormat('en-GB', { timeZone: pick.city.tz, hour: '2-digit', minute: '2-digit' }).format(now);
      var zone = pick.city.name === 'Singapore' ? 'Singapore time' : new Intl.DateTimeFormat('en-GB', { timeZone: pick.city.tz, timeZoneName: 'short' }).formatToParts(now).filter(function (x) { return x.type === 'timeZoneName'; })[0].value;
      // a Malay star pattern well above the horizon (the highest, if more than one is up)
      var up = MALAY.filter(function (m) { return m.i != null; }).map(function (m) { var a = altaz(SKY.s[m.i][0], SKY.s[m.i][1], L); return { text: m.text, alt: a[0] }; })
        .filter(function (m) { return m.alt > 12; }).sort(function (a, b) { return b.alt - a.alt; })[0];
      var malay = up ? ' Also in view: ' + up.text + '.' : '';
      var why = !pick.chosen && pick.city.name === 'Singapore' && pick.dark ? ', where it is night while London has daylight' : '';
      var lead = 'Right now: the sky over ' + pick.city.name + ' at ' + t + ' ' + zone + why + '. ';
      var star = 'The brightest star above the horizon is ' + best.name + ', in ' + best.con + '.' + malay;
      var day = pick.dark ? '' : pick.chosen ? ' It is daylight in ' + pick.city.name + ' just now, so these stars are hidden by the sun.' : ' It is daylight in both London and Singapore just now, so these stars are hidden by the sun.';
      note.textContent = lead + star + day;
    }
    panel(pick);
  }
  // The sky panel: which city is showing, a button for the other, and the visitor's animation setting (kept on this device). Star glow is fixed in CSS.
  var now$ = document.getElementById('sky-now'), swap$ = document.getElementById('sky-swap'), auto$ = document.getElementById('sky-auto');
  var motion$ = document.getElementById('sky-motion'), KEY = 'benar-sky';
  function panel(pick) {
    if (now$) now$.textContent = 'Showing ' + pick.city.name + (pick.chosen ? ', as you chose' : '');
    if (swap$) swap$.querySelector('span').textContent = 'See ' + pick.other.name + '’s sky' ;
    if (auto$) auto$.hidden = !pick.chosen;
  }
  if (swap$) swap$.addEventListener('click', function () {
    forced = el.getAttribute('data-city') === 'London' ? 'Singapore' : 'London'; draw();
    window.scrollTo({ top: 0, behavior: REDUCED || document.documentElement.classList.contains('still') ? 'auto' : 'smooth' });
  });
  if (auto$) auto$.addEventListener('click', function () { forced = null; draw(); });
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function save(v) { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) { /* settings simply are not remembered */ } }
  var prefs = load();
  function apply() {
    var still = typeof prefs.motion === 'boolean' ? !prefs.motion : REDUCED;
    document.documentElement.classList.toggle('still', still);
    if (motion$) motion$.checked = !still;
  }
  apply();
  if (motion$) motion$.addEventListener('change', function () { prefs.motion = motion$.checked; save(prefs); apply(); });

  // Brighter constellation in the hero, subtle below it: dim once the hero has mostly scrolled away.
  var entry = document.querySelector('.entry');
  if (entry && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (e) {
      document.documentElement.classList.toggle('sky-below', !e[0].isIntersecting);
    }, { rootMargin: '-55% 0px 0px 0px' }).observe(entry);
  }

  draw();
  var timer = setInterval(draw, 60000);
  // twinkling pauses when the sky is off screen or the tab is hidden
  if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { el.classList.toggle('paused', !e[0].isIntersecting); }).observe(el);
  document.addEventListener('visibilitychange', function () { if (document.hidden) { clearInterval(timer); } else { draw(); timer = setInterval(draw, 60000); } });
  window.__sky = { draw: draw, choose: choose, days: days, force: function (c) { forced = c; draw(); } };
})();
