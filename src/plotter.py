from bokeh.plotting import figure, show, output_file
from bokeh.palettes import Category10


class Plotter:

    def create_plot(self,
                    ideal_df,
                    mapped_df):

        p = figure(
            title="Ideal Functions and Test Points",
            x_axis_label="x",
            y_axis_label="y",
            width=1000,
            height=700
        )

        functions = mapped_df[
            "ideal_function"
        ].unique()

        for i, func in enumerate(functions):

            color = Category10[10][i]

            p.line(
                ideal_df["x"],
                ideal_df[func],
                legend_label=func,
                line_width=2,
                color=color
            )

            subset = mapped_df[
                mapped_df["ideal_function"] == func
            ]

            p.scatter(
    subset["x"],
    subset["y"],
    size=8,
    color=color
)

        output_file("ideal_functions.html")
        show(p)