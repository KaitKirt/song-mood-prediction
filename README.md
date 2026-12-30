# Song mood prediction

**Can you tell how happy a song sounds from its lyrics alone?**

I explored this question using 108,792 songs paired with Spotify valence scores. I compared TF-IDF and GloVe features, then looked at how the prediction task itself changed which songs the models got right.

[Read the full case study](https://kaitlynkirt.com/song-mood.html) · [Portfolio](https://kaitlynkirt.com/)

## What surprised me

I first predicted a continuous valence score and grouped predictions into sad, neutral and happy. Predictions tended to cluster near the middle. When I trained Ridge directly on the three categories, the number of correctly identified sad songs rose from **241 to 1,056**. For happy songs, it rose from **239 to 1,039**.

Those counts tell me which predictions improved. On their own, they don't tell me how many neutral songs the classifier got wrong.

## Direct classification with GloVe

![Weighted F1 and accuracy for four classifiers](comparison.png)

Random forest led the four classifiers with a weighted F1 of **0.4552** and **47% accuracy**. The target measures how positive the track sounds. A sad lyric can sit over an upbeat arrangement, and a lyrics-only model misses that context.

## Recreate the figure

Run these commands from the repository folder with Python 3.

```sh
python -m pip install -r requirements.txt
python plot_results.py
```

The script plots the published metrics from [results.csv](results.csv), transcribed from Table 8. This repository contains the results analysis only. The training pipeline and raw lyrics are excluded.

**Kaitlyn Kirt** · Artificial Intelligence · Universidad Complutense de Madrid · Spring 2026
