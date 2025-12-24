import os


class Config:
    OUTPUT_DIR = "output"
    DEFAULT_TIMEOUT = 10
    DEFAULT_THREADS = 10

    @staticmethod
    def ensure_directories():
        os.makedirs(Config.OUTPUT_DIR, exist_ok=True)
