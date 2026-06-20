import threading
import numpy as np
import sounddevice as sd

# Clase para reproducir audio usando la librería sounddevice
# Permite controlar la reproducción (play, pause, resume, stop) de forma thread-safe
class AudioPlayer:
    def __init__(self, samples, samplerate):
        """
        Inicializa el reproductor de audio.
        
        Args:
            samples: Array de numpy con las muestras de audio (mono o estéreo)
            samplerate: Frecuencia de muestreo en Hz (ej: 44100)
        """
        self.samples = samples  # Muestras de audio
        self.samplerate = samplerate  # Frecuencia de muestreo
        self.position = 0  # Posición actual en la reproducción
        self.playing = False  # Flag que indica si está reproduciendo
        self.stream = None  # Stream de audio (se inicializa al reproducir)
        self.lock = threading.Lock()  # Lock para sincronización entre threads

    def callback(self, outdata, frames, time, status):
        """
        Callback invocado por sounddevice para llenar el buffer de salida.
        Corre en un thread de audio en tiempo real.
        
        Args:
            outdata: Array donde escribir las muestras de audio
            frames: Número de frames a llenar
            time: Información de timing del stream
            status: Información sobre errores del stream
        """
        with self.lock:
            if not self.playing:
                outdata.fill(0)  # Si no está reproduciendo, envía silencio
                return
        
        # Calcula el fin del rango de muestras a leer
        end = self.position + frames
        chunk = self.samples[self.position:end]
        
        # Si el chunk es menor que lo solicitado, rellenamos con ceros y detenemos
        if len(chunk) < frames:
            outdata[:len(chunk)] = chunk
            outdata[len(chunk):].fill(0)
            self.playing = False
        else:
            outdata[:] = chunk  # Copia el chunk al buffer de salida
        
        self.position = end  # Avanza la posición

    def play(self):
        """
        Inicia o reanuda la reproducción de audio.
        Crea el stream de audio la primera vez que se llama.
        """
        if self.stream is None:
            # Detecta el número de canales (mono = 1, estéreo = 2)
            channels = 1
            if len(self.samples.shape) > 1:
                channels = self.samples.shape[1]
            
            # Crea el stream de audio con el callback como manejador de datos
            self.stream = sd.OutputStream(
                samplerate=self.samplerate,
                channels=channels,
                callback=self.callback
            )

            self.stream.start()  # Inicia el stream

        self.playing = True  # Marca como reproduciendo

    def pause(self):
        """Pausa la reproducción sin reiniciar la posición."""
        self.playing = False
    
    def stop(self):
        """Detiene la reproducción y reinicia la posición al inicio."""
        self.playing = False
        self.position = 0

    def resume(self):
        """Reanuda la reproducción desde la posición actual."""
        self.playing = True

    def close(self):
        """Cierra el stream de audio y libera recursos."""
        if self.stream:
            self.stream.stop()
            self.stream.close()
