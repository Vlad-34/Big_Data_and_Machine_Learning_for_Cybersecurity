import typing

class MapReduce:
    def __init__(self):
        self.data: dict[typing.Any, list] = {}

    def run(self, items: list[tuple]):
        self.data = {}
        for docId, docContent in items:
            self.map(docId, docContent)
        for key, values in self.data.items():
            self.reduce(key, values)

    def emit(self, key, value):
        self.data.setdefault(key, []).append(value)

    def map(self, docId, docContent):
        raise NotImplementedError("map function not implemented")

    def reduce(self, key, values):
        raise NotImplementedError("reduce function not implemented")