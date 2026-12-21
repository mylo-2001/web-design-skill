// Test harness: imports the code blocks extracted from SKILL.md (build/src/*.js) and exposes them to Playwright.
import { getProject, val, onChange, types } from '@theatre/core';
import { Transform } from 'ogl';
import { createHero } from './src/hero.js';
import { playIntro } from './src/play.js';
import { scrubOnScroll } from './src/scroll.js';
import { bindObject3D } from './src/object3d.js';
import { startHero } from './src/production.js';
import { loadStudioInDev } from './src/studio-dev.js';
import heroState from './src/hero-state.json';

window.T = {
  getProject, val, onChange, types, Transform,
  createHero, playIntro, scrubOnScroll, bindObject3D, startHero, loadStudioInDev, heroState,
};
