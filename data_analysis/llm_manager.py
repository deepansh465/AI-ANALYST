llm = None


def initialize_llm(model):
    global llm
    llm = model


def get_llm():
    return llm