// Boot: registers the built-in scenes, wires the app modules together and starts the player.
//   app/player.js     canvas, clock, audio, WebM recording
//   app/sidebar.js    scene list
//   app/exporter.js   MP4 export and the exported-videos list
//   app/generator.js  text → scene
import { $ } from './app/dom.js';
import { onSelect, select, startPlayer, wantedSceneId } from './app/player.js';
import { addScene, initSidebar, markActive } from './app/sidebar.js';
import { exportFilm, exportScene, initExporter } from './app/exporter.js';
import { initGenerator, loadSavedScenes } from './app/generator.js';
import { FILM_SCENES, FILM_TITLE } from './film/index.js';

const BUILT_IN = ['01-numbers', '02-colors', '03-birds', '04-fish', '05-walk', '06-face', '07-lipsync'];

// the URL is kept on each scene so export workers can import the same module
const load = async (path) => {
  const url = new URL(path, import.meta.url).href;
  return Object.assign((await import(url)).default, { url });
};
const scenes = await Promise.all(BUILT_IN.map((name) => load(`./scenes/${name}.js`)));
const film = await Promise.all(FILM_SCENES.map((name) => load(`./film/scenes/${name}.js`)));

initSidebar({ onSelect: select, onDownload: (scene) => exportScene(scene, { download: true }) });
onSelect((scene) => {
  markActive(scene.id);
  $('refine').disabled = !scene.generated;
});
initExporter();
initGenerator();

scenes.forEach(addScene);
film.forEach(addScene);
$('export-film').textContent = `Export film: ${FILM_TITLE} (${film.length} scene${film.length > 1 ? 's' : ''})`;
$('export-film').onclick = () => exportFilm(film, FILM_TITLE);
select([...scenes, ...film].find((scene) => scene.id === wantedSceneId) || scenes[0]);
startPlayer();
loadSavedScenes(wantedSceneId);
