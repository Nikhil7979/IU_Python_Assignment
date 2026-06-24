import pandas as pd


class DataLoader:
    """
    Loads CSV files into pandas DataFrames.
    """

    def __init__(self, train_path, ideal_path, test_path):
        self.train_path = train_path
        self.ideal_path = ideal_path
        self.test_path = test_path

    def load_data(self):
        train_df = pd.read_csv(self.train_path)
        ideal_df = pd.read_csv(self.ideal_path)
        test_df = pd.read_csv(self.test_path)

        return train_df, ideal_df, test_df