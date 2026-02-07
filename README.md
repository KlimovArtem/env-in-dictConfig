# Env in dictConfig
It's small patch to python logging, add support for environment variables to dictConfig scheme.

## Proposle
It's not a big deal, but I think it would be convenient if we could use environment variables to specify the path to the log files in the json or yaml configuration files of the python logging library.

What it looks like now:
```
version: 1
formaters:
  simple:
    format: "[%(levelname)s] -> %(message)s"
handlers:
  file:
    class: logging.FileHandler
    formatter: simple
    filename: path/to/log/file
    mode: w
logger:
  app_loger:
    - level: INFO
    - handlers:
      - file
```

I suggest using the same mechanism that is used to access external objects `ext://sys.stdout`. We can use something like `env://` 

```
version: 1
formaters:
  simple:
    format: "[%(levelname)s] -> %(message)s"
handlers:
  file:
    class: logging.FileHandler
    formatter: simple
    filename: env://APP_LOG_FILE
    mode: w
logger:
  app_loger:
    - level: INFO
    - handlers:
      - file
```

## How do this
It's a simple solution. We just add new prefix in `logging.config.BaseConfigurator.value_converters` and add new method `BaseConfigurator.env_convert` for convert value.

```
BaseConfigurator(object):
   
    value_converters = {
        'ext' : 'ext_convert',
        'cfg' : 'cfg_convert',
        'env' : 'env_convert',
    }

    def env_convert(self, value):
        try:
            return os.environ[value]
        except KeyError:
            raise ValueError("Unable to convert %r, variable with name %r don't set" % value)
```