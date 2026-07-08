def select_dataset(question: str, dataframes):
    """
    Select the most relevant dataframe based on
    the user's question and the dataframe columns.
    """

    question = question.lower()

    best_score = -1
    best_dataset = None

    for name, df in dataframes.items():

        score = 0

        # Filename match
        if name.lower() in question:
            score += 5

        # Column name matches
        for column in df.columns:
            if column.lower() in question:
                score += 2

        if score > best_score:
            best_score = score
            best_dataset = (name, df)

    # Fallback to first dataset
    if best_dataset is None:
        return next(iter(dataframes.items()))

    return best_dataset