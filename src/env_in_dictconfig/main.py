import os
import logging
import logging.config
from logging.config import DictConfigurator


class MyDictConfigurator(DictConfigurator):
    value_converters = {
        "ext": "ext_convert",
        "cfg": "cfg_convert",
        "env": "env_convert",
    }

    def env_convert(self, value):
        try:
            return os.environ[value]
        except KeyError:
            raise ValueError("Unable to convert %r, variable with name %r don't set" % value)


if __name__ == "__main__":
    logging.config.dictConfigClass = MyDictConfigurator
    print("\033[92mPatched")
