from src.data_loader import DataLoader
from src.selector import IdealFunctionSelector


def test_selector():

    loader = DataLoader(
        "data/train.csv",
        "data/ideal.csv",
        "data/test.csv"
    )

    train_df, ideal_df, test_df = loader.load_data()

    selector = IdealFunctionSelector(
        train_df,
        ideal_df
    )

    result = selector.select_functions()

    assert len(result) == 4