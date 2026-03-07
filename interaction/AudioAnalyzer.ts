import * as Tone from 'tone';

export class AudioCore {
    private droneSyn: Tone.PolySynth;
    private meter: Tone.Meter;
    private fft: Tone.FFT;
    private initialized = false;

    constructor() {
        this.droneSyn = new Tone.PolySynth(Tone.Synth, {
            oscillator: { type: 'fmsquare', modulationType: 'sawtooth', modulationIndex: 3 },
            envelope: { attack: 2.0, decay: 0.5, sustain: 0.8, release: 3.0 }
        });
        
        // Cuidando do Delay Reverb Orgânico
        const autoFilter = new Tone.AutoFilter("4n").start();
        const reverb = new Tone.Reverb(5);
        this.droneSyn.chain(autoFilter, reverb, Tone.Destination);
        
        this.meter = new Tone.Meter();
        this.fft = new Tone.FFT(32); // Usaremos pra corar o shaders depois
        Tone.Destination.connect(this.meter);
    }

    async wakeUpTones() {
        await Tone.start(); // Contexto só entra apos 1° Clique/Gestos
        this.droneSyn.triggerAttack(["C2", "G2", "C3", "D#3"]);
        this.initialized = true;
    }

    // Se usuário faz movimentos rápidos no pulso via FaceTracking 
    modulateBySpeed(deltaVel: number) {
        if(!this.initialized) return;
        const mappedFreq = Tone.options.updateInterval; // Lógica paramétrica adaptada ao JS/Rust delta
        this.droneSyn.set({ detune: deltaVel * 1000 }); // Detuna o coro inteiro dramaticamente ao movimento
    }

    getBassEnergy() {
         return Math.max(0, this.meter.getValue() as number); // O FBO reage pulsando ao batimento
    }
}