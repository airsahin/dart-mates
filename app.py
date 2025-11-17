import streamlit as st
from utils.game import DartGame

st.set_page_config(page_title="Dart Scoreboard", layout="wide")
st.title("Dart Scoreboard")

# Initialize session state
if "phase" not in st.session_state:
    st.session_state.phase = "setup"

if "game" not in st.session_state:
    st.session_state.game = DartGame()

if "form_key" not in st.session_state:
    st.session_state.form_key = 0

game = st.session_state.game

# Setup phase
if st.session_state.phase == "setup":
    start_score = st.radio("Starting score:", [301, 501])
    num_players = st.selectbox("Number of players:", list(range(2, 11)))

    player_names = []
    for i in range(num_players):
        name = st.text_input(f"Player {i+1}:", value=f"Player {i+1}", max_chars=8)
        player_names.append(name)

    if st.button("Start Game", type="primary", use_container_width=True):
        if all(name.strip() != "" for name in player_names):
            game.setup_game(player_names, start_score)
            st.session_state.phase = "play"
            st.rerun()  # Keep this one rerun for phase transition
        else:
            st.error("Please enter all player names.")

# Gameplay phase
elif st.session_state.phase == "play":
    cols = st.columns(len(game.players))
    for i, (player, score) in enumerate(zip(game.players, game.scores)):
        with cols[i]:
            if i == game.current_player and not game.winner:
                st.markdown(
                    f"""<div style='background-color:#4CAF50;color:white;padding:15px;
                         border-radius:10px;text-align:center;'>
                         <b>{player}</b><br>
                         <span style='font-size:32px'>{score}</span><br>
                         <small>Current Turn</small>
                         </div>""",
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    f"""<div style='border:1px solid #ddd;padding:15px;
                         border-radius:10px;text-align:center;'>
                         <b>{player}</b><br>
                         <span style='font-size:32px'>{score}</span>
                         </div>""",
                    unsafe_allow_html=True
                )

    # Use a form with key management to prevent double-click issues
    with st.form(f"throw_form_{st.session_state.form_key}", clear_on_submit=True):
        throw_text = st.text_input("Enter score:", value="0")
        submitted = st.form_submit_button("Submit Throw", type="primary", use_container_width=True)
        
        if submitted:
            try:
                throw = int(throw_text)
                if 0 <= throw <= 180:
                    result = game.submit_throw(throw)
                    if result == "win":
                        st.session_state.phase = "finished"
                    # Increment form key to force form reset
                    st.session_state.form_key += 1
                    st.rerun()
                else:
                    st.error("Score must be between 0 and 180.")
            except ValueError:
                st.error("Please enter a valid number.")

    if st.button("Reset Game"):
        st.session_state.game = DartGame()
        st.session_state.phase = "setup"
        st.session_state.form_key = 0
        st.rerun()

# Finished phase
elif st.session_state.phase == "finished":
    cols = st.columns(len(game.players))
    for i, (player, score) in enumerate(zip(game.players, game.scores)):
        with cols[i]:
            st.markdown(
                f"""<div style='border:1px solid #ddd;padding:15px;
                     border-radius:10px;text-align:center;'>
                     <b>{player}</b><br>
                     <span style='font-size:32px'>{score}</span>
                     </div>""",
                unsafe_allow_html=True
            )

    st.markdown(
        f"<h1 style='text-align: center; color: #28a745; font-size: 3em;'>🎉 🏆 {game.winner} wins! 🏆 🎉</h1>",
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Play Again", type="primary", use_container_width=True):
            game.setup_game(game.players, game.starting_score)
            st.session_state.phase = "play"
            st.session_state.form_key += 1
            st.rerun()

    with col2:
        if st.button("🔁 Reset Game", use_container_width=True):
            st.session_state.game = DartGame()
            st.session_state.phase = "setup"
            st.session_state.form_key = 0
            st.rerun()