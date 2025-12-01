# 🎯 Multiplayer Dart Scoreboard

https://dart-mates-production.up.railway.app/

A Streamlit web app for casual dart games with friends. Handles 2-10 players with simple scoring.

## Why I Built This

When playing darts with friends:
- Someone always got stuck with scoring duty
- Free apps were only for 2 players  
- Apps forced rules we don't always need (e.g., finishing with double)
- Apps didn't allow for more than 2 players

## Possible Future Improvements

- Login
- Save games to a database  
- Player stats and graphs
- Game history

## Tech Stack

- Streamlit (UI)
- Python (logic)
- Docker (deployment)
- Railway (hosting)
- Conda (environment)

## License

MIT License

## Local Development

```bash
conda env create -f environment.yml
conda activate dart_scoreboard
streamlit run app.py