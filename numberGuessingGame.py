import streamlit as st
import random

def run_game():
    # always print game name in top 
    _, header, _ = st.columns([2,5,1])
    with header :
        st.header("Number Guessing Game")


    # game start button in first visit 
    if "start" not in st.session_state:
        _, playGameButton, _ = st.columns([3,2,2])
        with playGameButton:
            if st.button("Play Game"):
                st.session_state["start"] = True
                st.rerun()



    # give option to set range after game started 
    elif "range" not in st.session_state:
        set_range()


    # generate a winning guess
    elif "winGuess" not in st.session_state:
        minRange, maxRange = st.session_state["range"]
        st.session_state.winGuess = random.randint(minRange, maxRange)
        st.session_state.attempts = 0
        st.rerun()
        

    # make input layout
    else:
        minRange, maxRange = st.session_state["range"]

        if "won" not in st.session_state and "lose" not in st.session_state :
            _, userInputField, _ = st.columns([2,2,2])
            with userInputField :
                userInput = st.text_input(f"Enter your Guess between {minRange} to {maxRange}.")
                
                if st.button("Confirm"):
                    if userInput.isdigit():
                        correctedInput = int(userInput)

                        if correctedInput < minRange or correctedInput > maxRange:
                            st.warning(f"Please guess between {minRange} to {maxRange}")

                        elif correctedInput == st.session_state.winGuess :
                            st.session_state.won = True
                            st.rerun()

                        elif correctedInput < st.session_state.winGuess :
                            st.session_state.attempts += 1
                            if st.session_state.attempts == 5:
                                st.session_state.lose = True
                                st.rerun()
                            st.warning("You guessed low.")

                        elif correctedInput > st.session_state.winGuess :
                            st.session_state.attempts += 1
                            if st.session_state.attempts == 5:
                                st.session_state.lose = True
                                st.rerun()
                            st.warning("You guessed high.")
                
                    else:
                        st.warning("Please enter a valid number ")


        elif "won" in st.session_state :
            _, winPrompt, _ = st.columns([2,4,2])
            with winPrompt :
                st.success("Congratulation !! You guessed it")

            _, replaySameRange, chooseNewRange, _= st.columns([3,2,2,3])
            with chooseNewRange :
                if st.button("Reset Range"):
                    reset_game(resetRange = True)
                
            with replaySameRange :
                if st.button("Replay"):
                    reset_game()

        elif "lose" in st.session_state:
            _, losePrompt, _ = st.columns([2,4,2])
            with losePrompt:
                st.warning(f"You loose. It was {st.session_state.winGuess}")

            _, replaySameRange, chooseNewRange, _ = st.columns([3,2,2,3])
            with chooseNewRange :
                if st.button("Reset Range"):
                    reset_game(resetRange = True)
                
            with replaySameRange :
                if st.button("Replay"):
                    reset_game()   


def set_range():
    _, slider, _, = st.columns([1,3,1])

    with slider :
        st.write("Select Range: ")
        gameRange = st.slider("Select Range :", 1, 250, (1, 25), label_visibility="collapsed")

    _, confirmButton, _ = st.columns([3,1,3])

    with confirmButton:
        if st.button("Confirm"):
                st.session_state["range"] = gameRange
                st.rerun()


def reset_game(resetRange = False):
    itemsToRemove = ["won", "lose", "winGuess", "attempts"]
    if resetRange :
        itemsToRemove.append("range")
    
    for item in itemsToRemove:
        if item in st.session_state:
            del st.session_state[item]
    st.rerun()


run_game()