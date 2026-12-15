const warmedPostImages = new Set();

function warmPostImage(link) {
  const source = link.dataset.img;
  if (!source || warmedPostImages.has(source)) return;

  warmedPostImages.add(source);
  new Image().src = source;
}

document.querySelectorAll('a[data-img]').forEach(link => {
  link.addEventListener('pointerenter', () => warmPostImage(link));
  link.addEventListener('focus', () => warmPostImage(link));
  link.addEventListener('touchstart', () => warmPostImage(link), { passive: true });
});
