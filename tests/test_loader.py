from src.data_loader import DataLoader


def test_loader():

    loader = DataLoader(
        "data/train.csv",
        "data/ideal.csv",
        "data/test.csv"
    )

    train_df, ideal_df, test_df = loader.load_data()

    assert train_df is not None
    assert ideal_df is not None
    assert test_df is not None