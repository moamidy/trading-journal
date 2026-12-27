# 📓 Trading Journal

My first web app built with Python + Flask + SQLite.

I built this to track my trades like a professional trader and improve my discipline.

## What it does
- Add a trade: pair, entry, exit, lot size, strategy, emotion
- Automatically calculates Total Gain, Win Rate, Total Trades
- Shows if I respected my plan or traded on emotion (FOMO, Fear, Revenge)
- Delete a trade if I make a mistake

## Why I built it
I trade Gold (XAU/USD) and I wanted to understand my mistakes instead of just looking at my balance.
This journal helps me see when I lose because of my strategy, and when I lose because of my emotions.

## How to run
```bash
pip install flask
python app.py