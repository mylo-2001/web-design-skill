# Performance and adaptive quality

## Adaptive resolution
The cheapest quality lever is the hardware scaling level: `1 / dpr` renders at full device density, `1` at CSS
pixels, `1.5` below CSS pixels. Fill rate drops with the square of the scale.

```js
// file: quality.js
export function stepQuality(engine, fps, options = {}) {
  const {
    minFps = 45,                       // below this, lower the resolution
    maxFps = 58,                       // above this, raise it again
    bestLevel = 1 / Math.min(window.devicePixelRatio || 1, 2),
    worstLevel = 1.5,
    step = 1.25,
  } = options;
  const level = engine.getHardwareScalingLevel();
  if (fps < minFps && level < worstLevel) {
    engine.setHardwareScalingLevel(Math.min(level * step, worstLevel));
  } else if (fps > maxFps && level > bestLevel) {
    engine.setHardwareScalingLevel(Math.max(level / step, bestLevel));
  }
  return engine.getHardwareScalingLevel();
}

export function autoQuality(engine, options = {}, intervalMs = 2000) {
  const id = setInterval(() => {
    if (engine.activeRenderLoops.length > 0) stepQuality(engine, engine.getFps(), options); // skip while paused
  }, intervalMs);
  return () => clearInterval(id);
}
```
- Check every 2 s, not every frame: `engine.getFps()` is an average and the canvas reallocates on each change.
- Skip the check while the loop is stopped (off-screen); FPS is meaningless then.
- `SceneOptimizer` with `HardwareScalingOptimization` in `@babylonjs/core/Misc/sceneOptimizer` is the built-in,
  heavier alternative that can also drop shadows, post-processes and particles [code, untested].

## Other levers, cheapest first
- Static scene parts: `mesh.freezeWorldMatrix()`, `material.freeze()` (call `unfreeze()` before changing it),
  `mesh.doNotSyncBoundingInfo = true`.
- No hover effects: `scene.skipPointerMovePicking = true` stops a ray pick on every pointer move.
- Repeated objects: `mesh.createInstance(name)` or thin instances, one draw call each group.
- Shadows: one `ShadowGenerator`, `mapSize` 1024 on desktop and 512 on phones; or bake shadows into a texture.
- Antialiasing: `antialias: true` on the engine is MSAA; skip FXAA/TAA post-processes on a product viewer.
- `scene.performancePriority` (`ScenePerformancePriority.Intermediate` / `Aggressive`) trades safety checks for
  speed in one switch [code, untested].
- Measure with `engine.getFps()`, the Inspector statistics pane (development only), or Chrome's Performance panel.
