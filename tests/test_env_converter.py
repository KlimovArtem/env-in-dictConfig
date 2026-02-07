import os

from env_in_dictconfig.main import MyDictConfigurator

os.environ["LOG_FILE"] = "tets"

CONFIG = {
    "version": 1,
    "formatters": {"simple": {"format": "%(levelname)-8s - %(message)s"}},
    "handlers": {
        "file": {"class": "logging.FileHandler", "formatter": "simple", "filename": "env://LOG_FILE", "mode": "w"}
    },
    "loggers": {
        "my_logger": {
            "level": "DEBUG",
            "handlers": [
                "file",
            ],
        },
    },
}


def test_converter():
    configurator = MyDictConfigurator(CONFIG)
    res = configurator.env_convert(value="LOG_FILE")
    assert res == os.environ["LOG_FILE"]


def test_load_conf():
    MyDictConfigurator(CONFIG).configure()
