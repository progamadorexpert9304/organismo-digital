import "./styles/global.css";
import * as THREE from "three";

// 1. Criar a Cena
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(
  75,
  window.innerWidth / window.innerHeight,
  0.1,
  1000,
);
camera.position.z = 5;

// 2. Renderizador (Quem desenha na tela usando a GPU do seu PC)
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setSize(window.innerWidth, window.innerHeight);
document.querySelector("#app")?.appendChild(renderer.domElement);

// 3. O Protótipo do Núcleo: Um Cubo Pulsante brilhante
const geometry = new THREE.IcosahedronGeometry(2, 0); // Uma forma geométrica doida de 20 lados
const material = new THREE.MeshBasicMaterial({
  color: 0x00ffcc,
  wireframe: true,
});
const core = new THREE.Mesh(geometry, material);
scene.add(core);

// 4. Ciclo de Animação de Alta Performance
function animate() {
  requestAnimationFrame(animate);

  // Fazendo a vida pulsar (rotacionar o eixo x e y ao longo do tempo)
  core.rotation.x += 0.01;
  core.rotation.y += 0.01;

  renderer.render(scene, camera);
}
animate();

// Ajuste dinâmico: Se você mudar o tamanho da janela, ele se arruma!
window.addEventListener("resize", () => {
  renderer.setSize(window.innerWidth, window.innerHeight);
  camera.aspect = window.innerWidth / window.innerHeight;
  camera.updateProjectionMatrix();
});
