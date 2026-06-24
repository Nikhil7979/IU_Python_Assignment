import numpy as np


class IdealFunctionSelector:
    """
    Selects the best ideal functions
    using least square error.
    """

    def __init__(self, train_df, ideal_df):
        self.train_df = train_df
        self.ideal_df = ideal_df

    def select_functions(self):

        selected = {}

        for train_col in ["y1", "y2", "y3", "y4"]:

            smallest_error = float("inf")
            best_function = None

            train_y = self.train_df[train_col]

            for i in range(1, 51):

                ideal_col = f"y{i}"
                ideal_y = self.ideal_df[ideal_col]

                sse = np.sum(
                    (train_y - ideal_y) ** 2
                )

                if sse < smallest_error:
                    smallest_error = sse
                    best_function = ideal_col

            selected[train_col] = {
                "ideal_function": best_function,
                "sse": smallest_error
            }

        return selected