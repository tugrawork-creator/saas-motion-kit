/* Seventh film · theme 110 Homing Arrow: the carried rig.

   The film is one scene per file, but four things have to survive every cut:
   the flat field, the giant arrow, the haptic ticks and the hook's waypoint
   pills. They are defined here ONCE, as pure functions of the film's global
   time. Each scene file mounts its own copy and asks for its own window:

       HomingRig.mount(hostElement, sceneStart, sceneDuration).addTo(timeline)

   Because every copy evaluates the same function, the last frame of one scene
   and the first frame of the next agree by construction, also in mid-motion.

   Seek-safe and deterministic: no clocks, no Math.random (the scatter uses a
   seeded generator), and only transform, opacity, clip-path and filter change. */
(function () {
  if (window.HomingRig) return;

  var OFF = "#F4F3EE";
  var TAU = Math.PI * 2;
  var RAD = Math.PI / 180;
  var ARROW_PATH = "M0 230V-230M-190 -40L0 -230L190 -40";
  var HALF = 230; // centre → tail / tip of the arrow, in its own units

  // Key times of the film (seconds). Scene files read these instead of retyping them.
  var T = { lock: 3.0, turn1: 4.5, turn2: 5.3, turn3: 6.05, here: 6.4, swing: 8.75, cta: 9.0, still: 11.2, end: 12 };

  /* ---- a keyframe track: value = f(globalTime) ---- */
  function Tr(v0) {
    var segs = [];
    function f(t) {
      var v = v0;
      for (var i = 0; i < segs.length; i++) {
        var s = segs[i];
        if (t <= s.t0) break;
        if (t >= s.t1) { v = s.v; continue; }
        return s.from + (s.v - s.from) * s.e((t - s.t0) / (s.t1 - s.t0));
      }
      return v;
    }
    f.to = function (v, t0, d, ease) {
      segs.push({ t0: t0, t1: t0 + d, from: segs.length ? segs[segs.length - 1].v : v0, v: v, e: gsap.parseEase(ease || "none") });
      return f;
    };
    return f;
  }
  function clamp01(x) { return x < 0 ? 0 : x > 1 ? 1 : x; }
  function mix(a, b, p) { return a + (b - a) * p; }

  /* ---- seeded scatter for the 38 waypoint pills ---- */
  function prng(seed) {
    return function () {
      seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
      var t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  var WAYS = (function () {
    var rnd = prng(110), out = [], tries = 0;
    var keepOut = [[30, 30, 640, 160], [30, 545, 610, 660], [30, 630, 830, 1080]]; // title, ticks, readout
    while (out.length < 38 && tries++ < 6000) {
      var x = 80 + rnd() * 920, y = 80 + rnd() * 920, ok = true, i;
      for (i = 0; i < keepOut.length; i++) {
        var k = keepOut[i];
        if (x > k[0] && x < k[2] && y > k[1] && y < k[3]) ok = false;
      }
      if (Math.hypot(x - 700, y - 492) < 74) ok = false; // the fan's hub
      for (i = 0; ok && i < out.length; i++) {
        if (Math.abs(out[i].x - x) < 84 && Math.abs(out[i].y - y) < 54) ok = false;
      }
      if (ok) out.push({ x: Math.round(x), y: Math.round(y) });
    }
    return out;
  })();

  var tracks = null;
  function build() {
    if (tracks) return tracks;
    var k = {};

    // field: slate → steel → pine in steps, then ONE flood of green
    k.steel = Tr(0).to(1, T.lock, 0.4, "sine.inOut");
    k.pine = Tr(0).to(0.5, T.turn1, 0.4, "sine.inOut").to(1, T.turn2, 0.4, "sine.inOut");
    k.flood = Tr(0).to(1, T.here, 0.5, "expo.out");

    // arrows: three ghosts with no bearing, then one that locks and homes in
    var lock = Tr(0).to(1, T.lock, 0.35, "power3.out");
    var wEnv = Tr(0).to(1, 0.3, 1.3, "sine.inOut");
    var W = [
      { b: 0, s: [[17, 0.46, 0.6], [7, 1.15, 2.1]] },
      { b: -90, s: [[20, 0.52, 2.4], [8, 1.3, 0.3]] },
      { b: 90, s: [[18, 0.4, 4.1], [9, 0.95, 1.2]] }
    ];
    var LOCKED = { x: 652, y: 452, r: 42 };
    var TAIL0 = { x: 700, y: 492 };
    var TAIL1 = { x: LOCKED.x - HALF * Math.sin(LOCKED.r * RAD), y: LOCKED.y + HALF * Math.cos(LOCKED.r * RAD) };
    function waver(n, t) {
      var tt = Math.min(t, T.lock), w = W[n], v = 0;
      for (var i = 0; i < w.s.length; i++) v += w.s[i][0] * Math.sin(TAU * w.s[i][1] * tt + w.s[i][2]);
      return w.b + wEnv(tt) * v;
    }
    var after = T.lock + 0.35;
    var turn = "power3.out", swing = "power3.inOut";
    var rot = Tr(42).to(26, T.turn1, 0.35, turn).to(11, T.turn2, 0.35, turn).to(0, T.turn3, 0.35, turn).to(225, T.swing, 0.6, swing);
    var cx = Tr(652).to(700, T.turn1, 0.35, turn).to(750, T.turn2, 0.35, turn).to(800, T.turn3, 0.35, turn).to(772, T.swing, 0.6, swing);
    var cy = Tr(452).to(450, T.turn1, 0.35, turn).to(448, T.turn2, 0.35, turn).to(446, T.turn3, 0.35, turn).to(330, T.swing, 0.6, swing);
    var sc = Tr(1).to(0.95, T.turn1, 0.35, turn).to(0.9, T.turn2, 0.35, turn).to(0.85, T.turn3, 0.35, turn).to(0.8, T.swing, 0.6, swing);
    var dEnv = Tr(0).to(1, after, 0.3, "sine.inOut").to(0, T.turn3 - 0.1, 0.4, "sine.inOut");
    function drift(t) { return dEnv(t) * 2 * Math.sin(TAU * 0.8 * (t - after)); } // hand-held, ±2°
    function pose(n, t) {
      if (n === 0 && t >= after) return { x: cx(t), y: cy(t), r: rot(t) + drift(t), s: sc(t) };
      var p = lock(t), w = waver(n, t), r = mix(w, LOCKED.r, p), s = mix(0.62, 1, p);
      return {
        x: mix(TAIL0.x, TAIL1.x, p) + s * HALF * Math.sin(r * RAD),
        y: mix(TAIL0.y, TAIL1.y, p) - s * HALF * Math.cos(r * RAD),
        r: r, s: s
      };
    }
    k.arrow = function (n) {
      return {
        x: function (t) { return pose(n, t).x; },
        y: function (t) { return pose(n, t).y; },
        rotation: function (t) { return pose(n, t).r; },
        scale: function (t) { return pose(n, t).s; },
        opacity: n === 0 ? Tr(0.27).to(1, T.lock, 0.2, "power2.out") : Tr(0.17).to(0, T.lock + 0.05, 0.25, "power2.in"),
        blur: n === 0 ? Tr(3).to(0, T.lock, 0.3, "power3.out") : Tr(3).to(9, T.lock, 0.3, "power2.in")
      };
    };

    // waypoint pills: twelve on the poster, the rest pile up, all let go at the lock
    k.way = function (i) {
      var born = i < 12 ? -1 : 0.45 + 1.9 * Math.pow((i - 11) / 26, 0.62);
      var gone = T.lock + (i % 7) * 0.02;
      return {
        opacity: function (t) { return clamp01((t - born) / 0.16) * (1 - clamp01((t - gone) / 0.2)); },
        scale: function (t) { return mix(0.6, 1, clamp01((t - born) / 0.16)) * mix(1, 0.72, clamp01((t - gone) / 0.2)); }
      };
    };

    // haptic ticks: one sweep at a constant pace, so closer spacing means faster clicks
    var pitch = Tr(109).to(45, T.lock, 0.35, "power2.out").to(24, T.turn1, 0.3, "power2.out").to(14, T.turn2, 0.3, "power2.out").to(45, T.swing, 0.6, swing);
    var base = Tr(0.55).to(0.9, T.here, 0.12, "none").to(0.6, T.swing, 0.6, "sine.inOut");
    var glow = Tr(1).to(0, T.here, 0.1, "none").to(1, 9.4, 0.1, "none").to(0, 10.78, 0.2, "sine.out");
    var STAGES = [
      { from: -1, go: 0.45, n: 4, v: 145 },
      { from: T.lock, go: after, n: 8, v: 145 },
      { from: T.turn1, go: T.turn1, n: 16, v: 180 },
      { from: T.turn2, go: T.turn2, n: 34, v: 330 },
      { from: T.here, go: 99, n: 34, v: 1 },
      { from: 9.35, go: 9.5, n: 8, v: 90, stop: 10.75 }
    ];
    function stage(t) {
      var s = STAGES[0];
      for (var i = 1; i < STAGES.length; i++) if (t >= STAGES[i].from) s = STAGES[i];
      return s;
    }
    function pulse(i, t) {
      var s = stage(t), tt = s.stop ? Math.min(t, s.stop) : t;
      var d = s.v * (tt - s.go) - i * pitch(t);
      if (d < 0 || i >= s.n) return 0;
      var age = (d % (s.n * pitch(t))) / s.v;
      return age < 0.3 ? Math.exp(-age / 0.075) * (1 - age / 0.3) : 0;
    }
    k.tick = function (i) {
      var born = i < 4 ? -1 : i < 8 ? T.lock + 0.05 : i < 16 ? T.turn1 + 0.05 : T.turn2 + 0.05;
      var gone = i < 8 ? 99 : T.swing;
      function vis(t) { return clamp01((t - born) / 0.2) * (1 - clamp01((t - gone) / 0.25)); }
      return {
        x: function (t) { return i * pitch(t); },
        opacity: function (t) { var b = base(t); return vis(t) * (b + (1 - b) * glow(t) * pulse(i, t)); },
        scaleY: function (t) { return 1 + 0.8 * glow(t) * pulse(i, t); }
      };
    };

    return (tracks = k);
  }

  // The flood grows out of the deploy chip's own pill (x 600–1000, y 108–170). The layer is
  // 1920 px square and hangs 420 px outside the frame, so its inset() never goes negative
  // (GSAP cannot interpolate a negative inset) and the 900 px corners still clear the frame.
  var FLOOD_CSS = "inset:auto;left:-420px;top:-420px;width:1920px;height:1920px;background:#1F9D55";
  function floodPath(p) {
    // plain numbers only: GSAP does not interpolate "12.00px"-style strings
    function L(a, b) { return Math.round(mix(a, b, p) * 100) / 100 + "px"; }
    return "inset(" + L(528, 0) + " " + L(500, 0) + " " + L(1330, 0) + " " + L(1020, 0) + " round " + L(31, 900) + ")";
  }

  function el(parent, cls, css) {
    var n = document.createElement("div");
    n.className = cls;
    if (css) n.style.cssText = css;
    parent.appendChild(n);
    return n;
  }

  function mount(host, start, dur) {
    var k = build(), end = start + dur, jobs = [];
    function varies(fn) {
      var v0 = fn(start);
      for (var t = start; t <= end + 1e-6; t += 1 / 60) if (Math.abs(fn(t) - v0) > 1e-4) return true;
      return false;
    }
    // Drive one numeric property from a track. The tween runs v0 → v0 + 1 and the
    // "ease" returns track(t) − v0, so the rendered value IS the track at every seek.
    function num(node, prop, fn) {
      var v0 = fn(start), from = {}, to = { duration: dur };
      from[prop] = v0;
      gsap.set(node, from);
      if (!varies(fn)) return;
      to[prop] = v0 + 1;
      to.ease = function (q) { return fn(start + q * dur) - v0; };
      jobs.push([node, from, to]);
    }
    function str(node, prop, fn, fmt) {
      var v0 = fn(start), from = {}, to = { duration: dur };
      from[prop] = fmt(v0);
      gsap.set(node, from);
      if (!varies(fn)) return;
      to[prop] = fmt(v0 + 1);
      to.ease = function (q) { return fn(start + q * dur) - v0; };
      jobs.push([node, from, to]);
    }
    function all(node, set) { for (var p in set) if (p !== "blur") num(node, p, set[p]); }
    var i, n;

    if (end > T.lock) num(el(host, "rig-field", "background:#4A6A78"), "opacity", k.steel);
    if (end > T.turn1) num(el(host, "rig-field", "background:#3E7468"), "opacity", k.pine);
    if (end > T.here) {
      // a scene either starts on the flood (p = 0 at its first frame) or lives after it
      if (varies(k.flood)) str(el(host, "rig-field", FLOOD_CSS), "clipPath", k.flood, floodPath);
      else el(host, "rig-field", "background:#1F9D55");
    }

    if (start < T.lock + 0.25) {
      for (i = 0; i < WAYS.length; i++) {
        n = el(host, "rig-way", "left:" + (WAYS[i].x - 31) + "px;top:" + (WAYS[i].y - 19) + "px");
        n.textContent = (i < 9 ? "0" : "") + (i + 1);
        n.setAttribute("data-layout-ignore", ""); // texture, not reading text
        all(n, k.way(i));
      }
    }

    for (i = start < T.lock + 0.35 ? 2 : 0; i >= 0; i--) {
      n = el(host, "rig-arrow");
      n.innerHTML = '<svg viewBox="-300 -300 600 600" aria-hidden="true"><path d="' + ARROW_PATH + '" fill="none" stroke="' + OFF +
        '" stroke-width="92" stroke-linecap="round" stroke-linejoin="round"/></svg>';
      var a = k.arrow(i);
      all(n, a);
      if (varies(a.blur) || a.blur(start) > 0.01) str(n, "filter", a.blur, function (v) { return "blur(" + Math.round(Math.max(0, v) * 1000) / 1000 + "px)"; });
    }

    var row = el(host, "rig-ticks");
    for (i = 0; i < 34; i++) {
      var tk = k.tick(i);
      if (!varies(tk.opacity) && tk.opacity(start) < 0.001) continue;
      all(el(row, "rig-tick"), tk);
    }

    return {
      addTo: function (tl) {
        for (var j = 0; j < jobs.length; j++) tl.fromTo(jobs[j][0], jobs[j][1], jobs[j][2], 0);
        return tl;
      }
    };
  }

  window.HomingRig = { T: T, mount: mount };
})();
