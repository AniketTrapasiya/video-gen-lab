// The scene list: one row per scene with a select button and a download button.
import { $ } from './dom.js';

const scenes = new Map(); // id → scene, in sidebar order
let handlers = { onSelect: () => {}, onDownload: () => {} };

/** @param {{onSelect: (scene: object) => void, onDownload: (scene: object) => void}} sceneHandlers */
export function initSidebar(sceneHandlers) {
  handlers = sceneHandlers;
}

export const allScenes = () => [...scenes.values()];

/** Adds a scene, or replaces the one with the same id (a refined generated scene keeps its row). */
export function addScene(scene) {
  scenes.set(scene.id, scene);
  let button = document.querySelector(`#scenes button[data-id="${scene.id}"]`);
  if (!button) {
    const row = document.createElement('div');
    row.className = 'scene-row';
    button = document.createElement('button');
    button.className = 'scene';
    button.dataset.id = scene.id;
    const download = document.createElement('button');
    download.className = 'dl';
    download.textContent = '⬇';
    download.title = 'Download this scene as MP4';
    row.append(button, download);
    $('scenes').appendChild(row);
  }
  button.textContent = scene.title;
  button.onclick = () => handlers.onSelect(scene);
  button.nextElementSibling.onclick = () => handlers.onDownload(scene);
}

export function markActive(id) {
  document.querySelectorAll('#scenes .scene').forEach((b) => b.classList.toggle('active', b.dataset.id === id));
}
