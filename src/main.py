from plotter import Plotter
from test_mapper import TestMapper
import os
print(os.getcwd())
from selector import IdealFunctionSelector
from data_loader import DataLoader
from database_manager import DatabaseManager


loader = DataLoader(
    "data/train.csv",
    "data/ideal.csv",
    "data/test.csv"
)

train_df, ideal_df, test_df = loader.load_data()

print("===== TRAIN DATA =====")
print(train_df.head())

print("\n===== IDEAL DATA =====")
print(ideal_df.head())

print("\n===== TEST DATA =====")
print(test_df.head())


db = DatabaseManager()

db.save_table(train_df, "training_data")
db.save_table(ideal_df, "ideal_functions")
db.save_table(test_df, "test_data")

print("\nDatabase created successfully!")
selector = IdealFunctionSelector(
    train_df,
    ideal_df
)

result = selector.select_functions()

print("\nSelected Ideal Functions")

for train_func, info in result.items():
    print(
        f"{train_func} "
        f"-> "
        f"{info['ideal_function']} "
        f"SSE={info['sse']}"
    )
    mapper = TestMapper(
    train_df,
    ideal_df,
    test_df,
    result
)

mapped_df = mapper.map_test_points()

print("\nMapped Test Points")
print(mapped_df.head())
db.save_table(
    mapped_df,
    "mapped_test_data"
)

print("\nMapped data saved.")
plotter = Plotter()
plotter.create_plot(
    ideal_df,
    mapped_df
)