import medical_data_visualizer

cat_plot = medical_data_visualizer.draw_cat_plot()
cat_plot.savefig("catplot.png")

heat_map = medical_data_visualizer.draw_heat_map()
heat_map.savefig("heatmap.png")
