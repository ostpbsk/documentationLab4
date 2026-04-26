# strategy_factory.py
import json
from strategies.ConsoleOutput import ConsoleOutput
from strategies.FileOutput import FileOutput
from strategies.KafkaOutput import KafkaOutput
from strategies.RedisOutput import RedisOutput

def get_strategy():
    with open("config/config.json") as f:
        config = json.load(f)

    output_type = config["output"]

    if output_type == "console":
        return ConsoleOutput()
    elif output_type == "file":
        return FileOutput()
    elif output_type == "kafka":
        return KafkaOutput()
    elif output_type == "redis":
        return RedisOutput()
    else:
        raise ValueError("Unknown output type")