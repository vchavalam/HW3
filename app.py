
import panel as pn
import pandas as pd
import plotly.express as px
from data import load_data, get_genres, filter_by_genre, get_top_artists

pn.extension("plotly")

df = load_data()

genre_select = pn.widgets.Select(
    name="Filter by Genre",
    options=["All"] + get_genres(df),
    value="All"
)

metric_select = pn.widgets.Select(
    name="Y-Axis Metric",
    options=["Energy", "Danceability", "Valence.", "Acousticness..", "Speechiness.", "Popularity"],
    value="Energy"
)

def plot_scatter(genre, metric):
    filtered = filter_by_genre(df, genre)
    fig = px.scatter(
        filtered,
        x="Beats.Per.Minute",
        y=metric,
        color="Genre",
        hover_name="Track.Name",
        hover_data=["Artist.Name"],
        title=f"BPM vs {metric} ({genre} songs)",
        template="plotly_dark"
    )
    return fig

def plot_top_artists(genre, metric):
    filtered = filter_by_genre(df, genre)
    avg = filtered.groupby("Artist.Name")[metric].mean().reset_index()
    avg = avg.sort_values(metric, ascending=False).head(10)
    fig = px.bar(
        avg,
        x="Artist.Name",
        y=metric,
        title=f"Top Artists by Average {metric} ({genre})",
        template="plotly_dark",
        color=metric,
        color_continuous_scale="viridis"
    )
    fig.update_layout(xaxis_tickangle=-35)
    return fig

scatter = pn.bind(plot_scatter, genre=genre_select, metric=metric_select)
bar = pn.bind(plot_top_artists, genre=genre_select, metric=metric_select)

sidebar = pn.Column(
    "## 🎵 Spotify Top 50 Explorer",
    "Use the filters below to explore the data.",
    genre_select,
    metric_select,
    width=250
)

main = pn.Column(
    pn.pane.Plotly(scatter, sizing_mode="stretch_width"),
    pn.pane.Plotly(bar, sizing_mode="stretch_width"),
)

dashboard = pn.Row(sidebar, main, sizing_mode="stretch_width")
dashboard.servable()