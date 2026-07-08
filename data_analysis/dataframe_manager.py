import pandas as pd
import os


class DataFrameManager:

    def __init__(self):
        self.dataframes = {}

    def load_data(self, folder_path):

        for file in os.listdir(folder_path):

            path = os.path.join(folder_path, file)

            if file.endswith(".csv"):

                self.dataframes[file] = pd.read_csv(path)

            elif file.endswith(".xlsx"):

                self.dataframes[file] = pd.read_excel(path)

    def get_dataframe(self, filename):

        return self.dataframes.get(filename)

    def get_all_dataframes(self):

        return self.dataframes


manager = DataFrameManager()