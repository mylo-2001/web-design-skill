# Motion: keyframe animation, per-frame updates, reduced motion

Used by `main.js` in `SKILL.md`. Both styles are [tested]: the turntable changes `rotation.y` over time, the float
changes `position.y`, and both stay still when the browser reports `prefers-reduced-motion: reduce`.

```js
// file: motion.js
import { Animation } from "@babylonjs/core/Animations/animation";
import "@babylonjs/core/Animations/animatable"; // side effect: scene.beginAnimation

export function addTurntable(scene, mesh) {
  const spin = new Animation("spin", "rotation.y", 30,
    Animation.ANIMATIONTYPE_FLOAT, Animation.ANIMATIONLOOPMODE_CYCLE);
  spin.setKeys([{ frame: 0, value: 0 }, { frame: 360, value: Math.PI * 2 }]); // 12 s per turn
  mesh.animations.push(spin);
  return scene.beginAnimation(mesh, 0, 360, true); // an Animatable: pause(), restart(), stop()
}

export function addFloat(scene, mesh, amplitude = 0.08) {
  const baseY = mesh.position.y;
  let t = 0;
  let paused = false;
  const observer = scene.onBeforeRenderObservable.add(() => {
    if (paused) return;
    t += scene.getEngine().getDeltaTime() / 1000; // time-based, not frame-based
    mesh.position.y = baseY + Math.sin(t * 1.5) * amplitude;
  });
  return {
    pause() { paused = true; },
    resume() { paused = false; },
    dispose() { scene.onBeforeRenderObservable.remove(observer); },
  };
}

export function followReducedMotion(onChange) {
  const query = window.matchMedia("(prefers-reduced-motion: reduce)");
  const apply = () => onChange(query.matches);
  apply();
  query.addEventListener("change", apply);
  return () => query.removeEventListener("change", apply);
}
```

- `Animation` + `scene.beginAnimation` suits fixed loops and anything you want to pause, speed up (`speedRatio`) or
  blend. `beginAnimation` needs the `Animations/animatable` side-effect import (pure barrel: `RegisterAnimatable()`)
  [docs, code].
- `scene.onBeforeRenderObservable` suits values computed from input or time. Scale by
  `engine.getDeltaTime()` so speed does not depend on the frame rate.
- `Animatable.restart()` resumes a paused animatable; it does not rewind [code].
- glTF clips arrive as `AnimationGroup`s: `group.play(true)`, `group.pause()`, `group.stop()`. The loader starts
  the first group automatically; `model.js` stops all of them so you decide.
- Easing for one-off transitions (camera fly-to): `animation.setEasingFunction(new CubicEase())` with
  `easingMode = EasingFunction.EASINGMODE_EASEOUT` [code, untested].

## Reduced motion
- Pause ambient motion (turntable, float, auto-rotation via `camera.useAutoRotationBehavior`), keep direct
  manipulation (drag, keys), set `camera.inertia = 0` so the view stops when the input stops.
- Camera fly-tos: jump instead of animating, or keep them under 200 ms.
- Listen for changes (`query.addEventListener("change", …)`); users toggle the setting without reloading.
