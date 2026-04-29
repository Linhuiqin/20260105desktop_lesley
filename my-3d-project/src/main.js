import * as THREE from 'three'

const app = document.querySelector('#app')
const renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'high-performance' })
renderer.setSize(window.innerWidth, window.innerHeight)
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2))
renderer.outputColorSpace = THREE.SRGBColorSpace
renderer.shadowMap.enabled = true
app.appendChild(renderer.domElement)

const scene = new THREE.Scene()
scene.background = new THREE.Color(0x9bd6ff)
scene.fog = new THREE.Fog(0x9bd6ff, 18, 42)

const camera = new THREE.PerspectiveCamera(50, window.innerWidth / window.innerHeight, 0.1, 120)
camera.position.set(0, 7.5, 12)

const hemi = new THREE.HemisphereLight(0xffffff, 0x4f8b3e, 1.1)
scene.add(hemi)

const sun = new THREE.DirectionalLight(0xffffff, 1.15)
sun.position.set(10, 16, 6)
sun.castShadow = true
sun.shadow.mapSize.set(1024, 1024)
scene.add(sun)

const ground = new THREE.Mesh(
  new THREE.CircleGeometry(24, 96),
  new THREE.MeshStandardMaterial({ color: 0x78c65a, roughness: 0.95, metalness: 0.02 })
)
ground.rotation.x = -Math.PI * 0.5
ground.receiveShadow = true
scene.add(ground)

const stoneMaterial = new THREE.MeshStandardMaterial({ color: 0xb8c3cf, roughness: 0.92 })
for (let i = 0; i < 14; i += 1) {
  const rock = new THREE.Mesh(new THREE.DodecahedronGeometry(0.3 + Math.random() * 0.35), stoneMaterial)
  const angle = Math.random() * Math.PI * 2
  const radius = 8 + Math.random() * 13
  rock.position.set(Math.cos(angle) * radius, 0.2, Math.sin(angle) * radius)
  rock.castShadow = true
  scene.add(rock)
}

const dino = new THREE.Group()
scene.add(dino)

const bodyMaterial = new THREE.MeshToonMaterial({ color: 0x4bbd7a })
const bellyMaterial = new THREE.MeshToonMaterial({ color: 0xd8ff9f })
const eyeMaterial = new THREE.MeshToonMaterial({ color: 0x111111 })
const cheekMaterial = new THREE.MeshToonMaterial({ color: 0xffa8a8 })
const outlineMaterial = new THREE.MeshBasicMaterial({
  color: 0x121212,
  side: THREE.BackSide,
})

const body = new THREE.Mesh(new THREE.CapsuleGeometry(1.1, 1.6, 6, 12), bodyMaterial)
body.rotation.z = Math.PI * 0.5
body.castShadow = true
dino.add(body)

const belly = new THREE.Mesh(new THREE.SphereGeometry(0.9, 20, 20), bellyMaterial)
belly.position.set(0.25, -0.15, 0)
belly.scale.set(1.05, 1.15, 0.9)
belly.castShadow = true
dino.add(belly)

const head = new THREE.Mesh(new THREE.SphereGeometry(0.95, 24, 24), bodyMaterial)
head.position.set(1.35, 0.72, 0)
head.castShadow = true
dino.add(head)

const snout = new THREE.Mesh(new THREE.SphereGeometry(0.56, 20, 20), bellyMaterial)
snout.position.set(1.9, 0.52, 0)
snout.scale.set(1.1, 0.8, 0.95)
snout.castShadow = true
dino.add(snout)

const leftEye = new THREE.Mesh(new THREE.SphereGeometry(0.08, 12, 12), eyeMaterial)
leftEye.position.set(1.95, 0.92, 0.2)
dino.add(leftEye)
const rightEye = leftEye.clone()
rightEye.position.z = -0.2
dino.add(rightEye)

const leftCheek = new THREE.Mesh(new THREE.SphereGeometry(0.1, 10, 10), cheekMaterial)
leftCheek.position.set(2.02, 0.55, 0.32)
dino.add(leftCheek)
const rightCheek = leftCheek.clone()
rightCheek.position.z = -0.32
dino.add(rightCheek)

const tail = new THREE.Mesh(new THREE.ConeGeometry(0.3, 1.65, 12), bodyMaterial)
tail.position.set(-1.55, 0.1, 0)
tail.rotation.z = -Math.PI * 0.58
tail.castShadow = true
dino.add(tail)

const leftLeg = new THREE.Mesh(new THREE.CapsuleGeometry(0.2, 0.65, 4, 8), bodyMaterial)
leftLeg.position.set(0.35, -1.05, 0.36)
leftLeg.castShadow = true
dino.add(leftLeg)
const rightLeg = leftLeg.clone()
rightLeg.position.z = -0.36
dino.add(rightLeg)

const leftFoot = new THREE.Mesh(new THREE.SphereGeometry(0.26, 12, 12), bodyMaterial)
leftFoot.position.set(0.45, -1.5, 0.36)
leftFoot.scale.set(1.2, 0.6, 1.5)
leftFoot.castShadow = true
dino.add(leftFoot)
const rightFoot = leftFoot.clone()
rightFoot.position.z = -0.36
dino.add(rightFoot)

const leftArm = new THREE.Mesh(new THREE.CapsuleGeometry(0.12, 0.45, 4, 6), bodyMaterial)
leftArm.position.set(1.08, -0.2, 0.66)
leftArm.rotation.z = Math.PI * 0.28
leftArm.castShadow = true
dino.add(leftArm)
const rightArm = leftArm.clone()
rightArm.position.z = -0.66
rightArm.rotation.z = -Math.PI * 0.28
dino.add(rightArm)

dino.position.set(0, 1.5, 0)

function addToonOutline(root) {
  const meshes = []
  root.traverse((obj) => {
    if (obj.isMesh) meshes.push(obj)
  })
  meshes.forEach((mesh) => {
    const outline = new THREE.Mesh(mesh.geometry, outlineMaterial)
    outline.scale.multiplyScalar(1.09)
    outline.position.copy(mesh.position)
    outline.rotation.copy(mesh.rotation)
    outline.quaternion.copy(mesh.quaternion)
    outline.renderOrder = 0
    mesh.renderOrder = 1
    mesh.add(outline)
  })
}

addToonOutline(dino)

const pointer = new THREE.Mesh(
  new THREE.TorusGeometry(0.35, 0.04, 12, 40),
  new THREE.MeshBasicMaterial({ color: 0x2d6dff })
)
pointer.rotation.x = Math.PI * 0.5
pointer.position.set(0, 0.03, 0)
pointer.visible = false
scene.add(pointer)

const hintEl = document.createElement('div')
hintEl.style.position = 'fixed'
hintEl.style.left = '50%'
hintEl.style.bottom = '28px'
hintEl.style.transform = 'translateX(-50%)'
hintEl.style.padding = '10px 16px'
hintEl.style.borderRadius = '12px'
hintEl.style.fontFamily = 'Inter, PingFang SC, Microsoft YaHei, sans-serif'
hintEl.style.fontSize = '16px'
hintEl.style.color = '#ffffff'
hintEl.style.background = 'rgba(18, 32, 60, 0.68)'
hintEl.style.border = '1px solid rgba(255, 255, 255, 0.24)'
hintEl.style.pointerEvents = 'none'
hintEl.textContent = '点击地面，恐龙会跑过去'
document.body.appendChild(hintEl)

const roarEl = document.createElement('div')
roarEl.style.position = 'fixed'
roarEl.style.left = '50%'
roarEl.style.top = '30%'
roarEl.style.transform = 'translate(-50%, -50%) scale(0.8)'
roarEl.style.padding = '8px 14px'
roarEl.style.borderRadius = '999px'
roarEl.style.fontFamily = hintEl.style.fontFamily
roarEl.style.fontWeight = '700'
roarEl.style.fontSize = '24px'
roarEl.style.color = '#fff'
roarEl.style.background = 'rgba(255, 113, 80, 0.9)'
roarEl.style.border = '2px solid rgba(255, 255, 255, 0.9)'
roarEl.style.boxShadow = '0 10px 28px rgba(0, 0, 0, 0.2)'
roarEl.style.opacity = '0'
roarEl.style.transition = 'opacity 220ms ease, transform 260ms ease'
roarEl.style.pointerEvents = 'none'
roarEl.textContent = '嗷呜!'
document.body.appendChild(roarEl)

const raycaster = new THREE.Raycaster()
const mouse = new THREE.Vector2()
const moveTarget = new THREE.Vector3(0, dino.position.y, 0)
let isMoving = false
let isSprinting = false
let roarTimeoutId = 0
let audioContext

function playRoar() {
  if (!audioContext) {
    const Context = window.AudioContext || window.webkitAudioContext
    if (!Context) return
    audioContext = new Context()
  }
  if (audioContext.state === 'suspended') {
    audioContext.resume()
  }
  const now = audioContext.currentTime
  const oscillator = audioContext.createOscillator()
  const gain = audioContext.createGain()
  oscillator.type = 'sawtooth'
  oscillator.frequency.setValueAtTime(280, now)
  oscillator.frequency.exponentialRampToValueAtTime(120, now + 0.25)
  gain.gain.setValueAtTime(0.0001, now)
  gain.gain.exponentialRampToValueAtTime(0.09, now + 0.03)
  gain.gain.exponentialRampToValueAtTime(0.0001, now + 0.3)
  oscillator.connect(gain)
  gain.connect(audioContext.destination)
  oscillator.start(now)
  oscillator.stop(now + 0.31)
}

function triggerRoarBubble() {
  roarEl.style.opacity = '1'
  roarEl.style.transform = 'translate(-50%, -50%) scale(1)'
  if (roarTimeoutId) window.clearTimeout(roarTimeoutId)
  roarTimeoutId = window.setTimeout(() => {
    roarEl.style.opacity = '0'
    roarEl.style.transform = 'translate(-50%, -50%) scale(0.82)'
  }, 520)
}

window.addEventListener('keydown', (event) => {
  if (event.key === 'Shift') {
    isSprinting = true
    if (isMoving) hintEl.textContent = '冲刺中! 按住 Shift 保持高速'
  }
})

window.addEventListener('keyup', (event) => {
  if (event.key === 'Shift') {
    isSprinting = false
    if (isMoving) hintEl.textContent = '移动中... 按住 Shift 可以冲刺'
  }
})

renderer.domElement.addEventListener('pointerdown', (event) => {
  const rect = renderer.domElement.getBoundingClientRect()
  mouse.x = ((event.clientX - rect.left) / rect.width) * 2 - 1
  mouse.y = -((event.clientY - rect.top) / rect.height) * 2 + 1
  raycaster.setFromCamera(mouse, camera)
  const hit = raycaster.intersectObject(ground, false)
  if (!hit.length) return
  moveTarget.copy(hit[0].point)
  moveTarget.y = dino.position.y
  pointer.position.set(hit[0].point.x, 0.03, hit[0].point.z)
  pointer.visible = true
  isMoving = true
  hintEl.textContent = isSprinting ? '冲刺中! 按住 Shift 保持高速' : '移动中... 按住 Shift 可以冲刺'
  triggerRoarBubble()
  playRoar()
})

const clock = new THREE.Clock()
const tmpDir = new THREE.Vector3()
const tmpLook = new THREE.Vector3()
const cameraFollowOffset = new THREE.Vector3(-6, 7, 8)

let animationId = 0
let isRunning = true

function animate() {
  animationId = requestAnimationFrame(animate)
  const delta = Math.min(clock.getDelta(), 0.035)
  const elapsed = clock.getElapsedTime()

  if (isMoving) {
    tmpDir.subVectors(moveTarget, dino.position)
    tmpDir.y = 0
    const distance = tmpDir.length()

    if (distance < 0.07) {
      isMoving = false
      pointer.visible = false
      hintEl.textContent = '到达目标，继续点击地面试试'
    } else {
      tmpDir.normalize()
      const speed = isSprinting ? 5.4 : 3
      dino.position.addScaledVector(tmpDir, Math.min(distance, speed * delta))
      const targetYaw = Math.atan2(tmpDir.x, tmpDir.z)
      dino.rotation.y = THREE.MathUtils.lerp(dino.rotation.y, targetYaw, 0.16)
    }
  }

  const gaitFrequency = isMoving ? (isSprinting ? 18 : 12) : 3.5
  const gaitAmplitude = isMoving ? (isSprinting ? 0.3 : 0.22) : 0.04
  const walkWave = Math.sin(elapsed * gaitFrequency) * gaitAmplitude
  leftLeg.rotation.x = walkWave
  rightLeg.rotation.x = -walkWave
  leftArm.rotation.x = -walkWave * 0.75
  rightArm.rotation.x = walkWave * 0.75
  tail.rotation.y = Math.sin(elapsed * 5.2) * 0.28 + (isMoving ? -0.06 : 0)
  head.position.y = 0.72 + Math.sin(elapsed * (isMoving ? 10 : 4)) * (isMoving ? 0.08 : 0.03)

  tmpLook.copy(dino.position)
  const desiredCamera = tmpLook.clone().add(cameraFollowOffset)
  camera.position.lerp(desiredCamera, 0.055)
  camera.lookAt(tmpLook.x, tmpLook.y + 0.9, tmpLook.z)

  renderer.render(scene, camera)
}

animate()

document.addEventListener('visibilitychange', () => {
  if (document.hidden) {
    isRunning = false
    cancelAnimationFrame(animationId)
  } else if (!isRunning) {
    isRunning = true
    clock.getDelta()
    animate()
  }
})

window.addEventListener('resize', () => {
  camera.aspect = window.innerWidth / window.innerHeight
  camera.updateProjectionMatrix()
  renderer.setSize(window.innerWidth, window.innerHeight)
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2))
})