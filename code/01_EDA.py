# %%

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("../dataset.csv", sep=",")
df.head(20)

# %%

df.columns.to_list()

# %%


df_top_artists = df[[
            'artists',
            'popularity',
            'duration_ms',
            'danceability',
            'energy',
            'key',
            'mode',
            'speechiness',
            'acousticness',
            'valence',
            'tempo',
            'track_genre'
]]
df_notes.head(10)

# %%

