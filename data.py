
import pandas as pd


def load_data():
    df = pd.read_csv("top50spotify.csv", encoding="latin-1", index_col=0)
    df.columns = df.columns.str.strip()
    return df


def get_genres(df):
    return sorted(df["Genre"].unique().tolist())


def filter_by_genre(df, genre):
    if genre == "All":
        return df
    return df[df["Genre"] == genre]


def get_top_artists(df, n=10):
    return df["Artist.Name"].value_counts().head(n).reset_index()