import sys
import time
from typing import TextIO, NoReturn

class CryptoLogger:
    def __init__(self, stream: TextIO = sys.stdout) -> None:
        self.stream: TextIO = stream

    def _stamp(self) -> str:
        return f"[BLOCK-{(int(time.time()) % 86400):05d}]"

    def info(self, msg: str, coin: str = "BTC") -> None:
        self.stream.write(f"{self._stamp()} \u26a1 {coin} >>> {msg}\
")
        self.stream.flush()

    def error(self, msg: str, code: int = 404) -> None:
        self.stream.write(f"{self._stamp()} \U0001f480 ERR[{code}] >>> {msg}\
")
        self.stream.flush()

    def fatal(self, msg: str) -> NoReturn:
        self.stream.write(f"{self._stamp()} \U0001f525 PANIC >>> {msg}\
")
        self.stream.flush()
        sys.exit(1)

logger = CryptoLogger()
