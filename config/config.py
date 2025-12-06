from dataclasses import dataclass
from environs import Env

@dataclass
class Bot():
    token: str

@dataclass
class LogSettings:
    log_level : str
    log_format : str

@dataclass
class config:
    bot : Bot
    log_settings : LogSettings

def load_config(path : str | None = None) -> config:
    env = Env()
    env.read_env(path)
    return config(
        bot=Bot(token=env('BOT_TOKEN')),
        log_settings=LogSettings(log_level=env('LOG_LEVEL'), log_format=('LOG_FORMAT'))
    )
