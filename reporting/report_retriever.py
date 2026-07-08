retriever = None


def initialize_report_retriever(r):

    global retriever
    retriever = r


def get_report_retriever():

    return retriever