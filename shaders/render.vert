uniform sampler2D tPositions; // Pega posições da FBO ping-pong
varying vec3 vColor;
varying float vDepth;

void main() {
    // Buscar a posição e velocidade calculada da GPGPU baseado no ID instanciado
    vec3 computePos = texture2D(tPositions, instanceUV).xyz;
    
    vec4 mvPosition = modelViewMatrix * vec4(computePos, 1.0);
    gl_Position = projectionMatrix * mvPosition;

    // Cálculo da atenuação fotorealista (tamanho muda com profundidade)
    gl_PointSize = (100.0 / -mvPosition.z) * 1.5;

    // Paleta Termodinâmica Baseada na Aceleração e Raio
    float radiusDist = length(computePos);
    vec3 coreColor = vec3(0.1, 0.6, 1.0); // Cíano Eletro-quântico
    vec3 coronaColor = vec3(1.0, 0.2, 0.6); // Neon Rosa Plasma

    vColor = mix(coreColor, coronaColor, radiusDist * 0.1);
    vDepth = -mvPosition.z;
}