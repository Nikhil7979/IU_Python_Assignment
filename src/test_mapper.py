import pandas as pd
import numpy as np


class TestMapper:

    def __init__(self, train_df, ideal_df, test_df, selected_functions):
        self.train_df = train_df
        self.ideal_df = ideal_df
        self.test_df = test_df
        self.selected_functions = selected_functions

    def map_test_points(self):

        results = []

        thresholds = {}

        # Calculate threshold for each selected function
        for train_col, info in self.selected_functions.items():

            ideal_col = info["ideal_function"]

            diff = np.abs(
                self.train_df[train_col] -
                self.ideal_df[ideal_col]
            )

            max_dev = diff.max()

            thresholds[ideal_col] = (
                max_dev * np.sqrt(2)
            )

        # Check every test point
        for _, row in self.test_df.iterrows():

            x = row["x"]
            y = row["y"]

            best_function = None
            smallest_delta = float("inf")

            for ideal_col, threshold in thresholds.items():

                ideal_row = self.ideal_df[
                    self.ideal_df["x"] == x
                ]

                if ideal_row.empty:
                    continue

                ideal_y = ideal_row.iloc[0][ideal_col]

                delta = abs(y - ideal_y)

                if delta <= threshold:
                    if delta < smallest_delta:
                        smallest_delta = delta
                        best_function = ideal_col

            if best_function:

                results.append({
                    "x": x,
                    "y": y,
                    "delta_y": smallest_delta,
                    "ideal_function": best_function
                })

        return pd.DataFrame(results)