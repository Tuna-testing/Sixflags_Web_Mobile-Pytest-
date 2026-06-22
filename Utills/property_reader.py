import os

class PropertyReader:
    _props = None

    @classmethod
    def _load_properties(cls):
        if cls._props is None:
            props = {}
            filepath = os.path.join(os.path.dirname(__file__), "config.properties")
            with open(filepath, "r") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#"):
                        key, value = line.split("=", 1)
                        props[key.strip()] = value.strip()
            cls._props = props
        return cls._props

    @classmethod
    def get_prop(cls, prop_name):
        props = cls._load_properties()
        return props.get(prop_name)
