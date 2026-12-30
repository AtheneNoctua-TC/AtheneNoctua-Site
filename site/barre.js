const scene = document.querySelector('.scene'), bascule = document.querySelector('.bascule');
const langue = document.querySelector('.langue'), marque = document.querySelector('.marque');

function apropos(on) {
  if (on) scrollTo(0, 0);
  else { scene.classList.remove('fini'); scene.offsetHeight; } // réafficher le contenu d'abord, sinon pas de fondu au retour
  scene.classList.toggle('ouvert', on);
  bascule.setAttribute('aria-pressed', on);
  scene.querySelector('main').inert = on;
}
document.getElementById('apropos').ontransitionend = e => {
  if (e.propertyName === 'transform' && scene.classList.contains('ouvert')) scene.classList.add('fini');
};
bascule.onclick = () => apropos(!scene.classList.contains('ouvert'));
// sur l'accueil, le logo referme « À propos » ; ailleurs, le lien ramène à l'accueil
marque.onclick = e => { if (marque.pathname === location.pathname) { e.preventDefault(); apropos(false); } };

// même page dans l'autre langue, « À propos » reste ouvert
langue.onchange = () => {
  location.href = location.pathname.replace(/^\/(fr|en)\//, `/${langue.value}/`) + (scene.classList.contains('ouvert') ? '#a-propos' : '');
};
onpageshow = () => { langue.value = document.documentElement.lang; }; // le bouton Retour peut restaurer l'ancien choix
if (location.hash === '#a-propos') { history.replaceState(null, '', location.pathname); apropos(true); }

const copie = document.querySelector('.copie');
let attente;
document.querySelector('.copier').onclick = async e => {
  await navigator.clipboard.writeText(e.target.textContent); // en cas d'échec : pas de confirmation, l'adresse reste lisible
  copie.firstElementChild.hidden = false;
  copie.classList.add('visible');
  clearTimeout(attente);
  attente = setTimeout(() => copie.classList.remove('visible'), 2000);
};
