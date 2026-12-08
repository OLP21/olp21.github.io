// "Attention field": a dot grid; dots near the cursor light up, grow and lean toward it
// (strength = attention-like gaussian falloff). No connecting lines. Subtle, readable, cheap.
(() => {
  const touchOnly = matchMedia('(hover: none), (pointer: coarse)').matches;
  if (touchOnly) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const c = document.createElement('canvas');
  c.id = 'bg'; document.body.prepend(c);
  const ctx = c.getContext('2d');
  const ACC = [47, 79, 214];
  const GAP = 28, RADIUS = 170;
  let W, H, dpr, dots = [], mouse = { x: -999, y: -999 }, cur = { x: -999, y: -999 }, t = 0;

  function resize() {
    dpr = Math.min(devicePixelRatio || 1, 2);
    W = innerWidth; H = innerHeight;
    c.width = W * dpr; c.height = H * dpr; c.style.width = W + 'px'; c.style.height = H + 'px';
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    dots = [];
    for (let y = GAP / 2; y < H + GAP; y += GAP)
      for (let x = GAP / 2; x < W + GAP; x += GAP) dots.push({ x, y, ox: x, oy: y });
  }
  addEventListener('resize', resize); resize();
  addEventListener('pointermove', e => { mouse.x = e.clientX; mouse.y = e.clientY; });
  addEventListener('pointerleave', () => { mouse.x = mouse.y = -999; });

  function frame() {
    t += 0.016;
    cur.x += (mouse.x - cur.x) * 0.18; cur.y += (mouse.y - cur.y) * 0.18;
    ctx.clearRect(0, 0, W, H);
    for (const d of dots) {
      const dx = d.ox - cur.x, dy = d.oy - cur.y, dist = Math.hypot(dx, dy);
      const w = dist < RADIUS ? Math.exp(-(dist * dist) / (2 * (RADIUS / 2.4) ** 2)) : 0;
      // dots are pulled slightly toward the cursor, like tokens attending to a query
      d.x = d.ox - dx * w * 0.22 + (reduce ? 0 : Math.sin(t + d.oy * 0.02) * 0.6);
      d.y = d.oy - dy * w * 0.22;
      ctx.fillStyle = `rgba(${ACC},${0.13 + w * 0.75})`;
      ctx.beginPath(); ctx.arc(d.x, d.y, 1.1 + w * 1.9, 0, 6.283); ctx.fill();
    }
    if (!reduce) requestAnimationFrame(frame);
  }
  frame();
  if (reduce) addEventListener('pointermove', () => requestAnimationFrame(frame));
})();

// gentle parallax for the hero patchwork
(() => {
  const hw = document.querySelector('.hero-wrap');
  if (!hw || matchMedia('(prefers-reduced-motion: reduce)').matches || matchMedia('(hover: none), (pointer: coarse)').matches) return;
  addEventListener('pointermove', e => {
    hw.style.setProperty('--mx', (e.clientX / innerWidth - .5) * 2);
    hw.style.setProperty('--my', (e.clientY / innerHeight - .5) * 2);
  });
})();
