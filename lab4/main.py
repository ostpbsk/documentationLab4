
from context.OutputContext import OutputContext
from strategy_factory import get_strategy
from readers.ApiReader import ApiReader   # instead of CsvReader


def main():
    reader = ApiReader()
    data = reader.read()

    strategy = get_strategy()
    context = OutputContext(strategy)

    context.execute(data)

if __name__ == "__main__":
    main()