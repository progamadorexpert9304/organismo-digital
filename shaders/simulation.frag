uniform float uTime;
uniform vec3 uMouse;
uniform float uPulseFreq;
uniform float uDelta;

// Inclui lógica de Curl Noise de uma biblioteca externa local
#include "./utils/noise4D.glsl"

void main() {
    vec2 uv = gl_FragCoord.xy / resolution.xy;
    vec4 tmpPos = texture2D(tPosition, uv);
    vec3 pos = tmpPos.xyz;
    
    // Campo Morfogenético: Fluidos, Caos e Ordem combinados (Curl Noise baseado no tempo)
    vec3 noiseDirection = curlNoise(vec4(pos * 0.5, uTime * 0.1));
    
    // Comportamento do Predador/Atração Magnética (Cursor da WebRTC)
    vec3 dirMouse = uMouse - pos;
    float distMouse = length(dirMouse);
    float attraction = smoothstep(5.0, 0.0, distMouse);
    vec3 steerMouse = normalize(dirMouse) * attraction * uPulseFreq;

    // Coesão em Fibras
    vec3 newVelocity = noiseDirection * 0.5 + steerMouse * 2.5;
    
    pos += newVelocity * uDelta;
    
    // Limite espacial toroidal esférico
    float maxRadius = 15.0;
    if(length(pos) > maxRadius) {
        pos = normalize(pos) * maxRadius * -0.9; 
    }

    gl_FragColor = vec4(pos, 1.0);
}