class IntelError(Exception):
    """Base class for all pipeline errors."""
    pass


class InvalidIOCError(IntelError):
    def __init__(self, raw: str):
        super().__init__(f"Invalid IOC: {raw!r}")
        self.raw = raw


class ScannerError(IntelError):
    def __init__(self, source: str, message: str):
        super().__init__(f"[{source}] {message}")
        self.source = source
        self.message = message


class ScannerTimeoutError(ScannerError):
    pass


class ScannerAuthError(ScannerError):
    pass


class ScannerRateLimitError(ScannerError):
    pass


class ScannerDataError(ScannerError):
    pass


class NormalizationError(IntelError):
    def __init__(self, source: str, field: str):
        super().__init__(f"[{source}] Missing or invalid field: {field}")
        self.source = source
        self.field = field


class CorrelationError(IntelError):
    pass


class StorageError(IntelError):
    pass


class RecordWriteError(StorageError):
    def __init__(self, path: str):
        super().__init__(f"Failed to write record to {path}")
        self.path = path


class RecordReadError(StorageError):
    def __init__(self, path: str):
        super().__init__(f"Failed to read record from {path}")
        self.path = path


class ConfigError(IntelError):
    pass
