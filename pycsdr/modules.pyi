from pycsdr.types import Format, AgcProfile

version: str = ...
csdr_version: str = ...


class Writer:
    ...


class Reader:
    def read(self) -> memoryview:
        ...


class Buffer(Writer):
    def __init__(self, format: Format, size: int=None):
        ...

    def getFormat(self) -> Format:
        ...

    def getReader(self) -> BufferReader:
        ...

    def write(self, data: bytes) -> None:
        ...


class BufferReader(Reader):
    def __init__(self, buffer: Buffer):
        ...

    def stop(self) -> None:
        ...

    def resume(self) -> None:
        ...

    def read(self) -> bytes:
        ...


class Source:
    def setWriter(self, writer: Writer) -> None:
        ...

    def getOutputFormat(self) -> Format:
        ...


class Sink:
    def setReader(self, reader: Reader) -> None:
        ...

    def getInputFormat(self) -> Format:
        ...


class Module(Source, Sink):
    def stop(self) -> None:
        ...


class TcpSource(Source):
    def __init__(self, port: int, format: Format):
        ...

    def stop(self) -> None:
        ...


class Fft(Module):
    def __init__(self, size: int, every_n_samples: int):
        ...

    def setEveryNSamples(self, every_n_samples: int) -> None:
        ...


class LogPower(Module):
    def __init__(self, add_db: float = 0.0):
        ...


class LogAveragePower(Module):
    def __init__(self, add_db: float, fft_size: int, avg_number: int):
        ...

    def setAvgNumber(self, avg_number: int) -> None:
        ...


class FftSwap(Module):
    def __init__(self, fft_size: int):
        ...


class FftAdpcm(Module):
    def __init__(self, fft_size: int):
        ...


class FirDecimate(Module):
    def __init__(self, decimation: int, transition: float = 0.05, cutoff: float = 0.5):
        ...


class Bandpass(Module):
    def __init__(self, low_cut: float = 0.0, high_cut: float = 0.0, transition: float = 0.0, use_fft: bool = True):
        ...

    def setBandpass(self, low_cut: float, high_cut: float) -> None:
        ...


class Shift(Module):
    def __init__(self, rate: float = 0.0):
        ...

    def setRate(self, rate: float):
        ...


class Convert(Module):
    def __init__(self, inFormat: Format, outFormat: Format):
        ...


class Squelch(Module):
    def __init__(self, decimation: int, reportInterval: int):
        ...

    def setSquelchLevel(self, level: float) -> None:
        ...

    def setPowerWriter(self, writer: Writer) -> None:
        ...

    def setReportInterval(self, reportInterval: int) -> None:
        ...


class FractionalDecimator(Module):
    def __init__(self, format: Format, decimation: float, numPolyPoints: int = 12, prefilter: bool = False):
        ...


class FmDemod(Module):
    def __init__(self):
        ...


class StereoFractionalDecimator(Module):
    def __init__(self, format: Format, rateMPX: float, decimation: float, tau: float = 50e-6, numPolyPoints: int = 12, prefilter: bool = False):
        ...


class BCFmDemod(Module):
    def __init__(self):
        ...


class Limit(Module):
    def __init__(self,format: Format, maxAmplitude: float = 1.0):
        ...


class NfmDeemphasis(Module):
    def __init__(self, sampleRate: int):
        ...


class WfmDeemphasis(Module):
    def __init__(self, sampleRate: int, tau: float):
        ...


class Agc(Module):
    def __init__(self, format: Format):
        ...

    def setProfile(self, profile: AgcProfile) -> None:
        ...

    def setMaxGain(self, maxGain: float) -> None:
        ...

    def setInitialGain(self, gain: float) -> None:
        ...

    def setReference(self, reference: float) -> None:
        ...


class AmDemod(Module):
    def __init__(self):
        ...


class DcBlock(Module):
    def __init__(self):
        ...


class RealPart(Module):
    def __init__(self):
        ...


class AudioResampler(Module):
    def __init__(self, format: Format, inputRate: int, outputRate: int):
        ...


class AdpcmEncoder(Module):
    def __init__(self, format: Format, sync: bool = False):
        ...


class Downmix(Module):
    def __init__(self, format: Format, channels: int = 2):
        ...


class Gain(Module):
    def __init__(self, format: Format, gain: float):
        ...


class TimingRecovery(Module):
    def __init__(self, format: Format, decimation: int, loopGain: float, maxError: float):
        ...


class DBPskDecoder(Module):
    def __init__(self):
        ...


class VaricodeDecoder(Module):
    def __init__(self):
        ...

class PhaseDemod(Module):
    def __init__(self):
        ...


class FskUartDecoder(Module):
    """Native audio FSK to timed 8N1/8P1 UART runs (FLOAT → CHAR).

    Output lines: bits comma-separated-start-samples hex-octets.
    Parity is not validated; a protocol checksum must validate candidate runs.
    """
    def __init__(self, sampleRate: int, baudRate: float = 1200,
                 markFreq: float = 1300, spaceFreq: float = 2100,
                 gapChars: float = 3.5, maxFrame: int = 264):
        ...


class RttyDecoder(Module):
    def __init__(self, invert: bool = False):
        ...

class BaudotDecoder(Module):
    def __init__(self):
        ...

class Lowpass(Module):
    def __init__(self, format: Format, cutoff: float, transition: float = 0.05):
        ...

class ExecModule(Module):
    def __init__(self, inFormat: Format, outFormat: Format, args: list[str], flushSize: int = 0):
        ...

    def setArgs(self, args: list[str]) -> None:
        ...

    # sends a SIGHUP to the child process. check if this feature is available on the program in use.
    def reload(self) -> None:
        ...

    # if SIGHUP is not available, you can perform a hard restart.
    def restart(self) -> None:
        ...

class Throttle(Module):
    def __init__(self, format: Format, rate: int, chunkSize: int = 8096):
        ...

class CwDecoder(Module):
    def __init__(self):
        ...

class MFRttyDecoder(Module):
    def __init__(self):
        ...

class SstvDecoder(Module):
    def __init__(self):
        ...

class NoiseFilter(Module):
    def __init__(self, threshold: float = 0.0, fftSize: int = 1024, wndSize: int = 16, decay: float = 0.05, attack: float = 0.2):
        ...

    def setThreshold(self, threshold: float) -> None:
        ...

    def setWndSize(self, wndSize: int) -> None:
        ...

    def setFftSize(self, fftSize: int) -> None:
        ...

    def setDecay(self, decay: float) -> None:
        ...

    def setAttack(self, attack: float) -> None:
        ...
