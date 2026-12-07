# Lab 3: Chatbot page
# TODO: Rename this file to fit your page. Keep the number at the front.
#
# A chatbot built with Pydantic AI (see the Pydantic AI pages on Canvas).
# It should:
#   - use a Pydantic AI Agent with instructions that fit your project's theme (no tools yet)
#   - use Streamlit's chat elements: st.chat_message and st.chat_input
#   - remember the conversation (message_history, saved in st.session_state)
#   - use try/except so an error shows a message instead of crashing the page
#   - stay on theme, without using any API or external data
#
# Your Gemini API key goes in .streamlit/secrets.toml as GOOGLE_API_KEY.

import streamlit as st
from pydantic_ai import Agent
from pydantic_ai.models.fallback import FallbackModel

#COPY PASTED FROM TEST AGENT WE PRACTICED ON BEFORE'''

agent = Agent(
    FallbackModel("google:gemini-3.5-flash-lite","google:gemini-3.1-flash-lite", "google:gemini-3.8-flash"),
        instructions=(
            "You are a helpful assistant that answers questions and provides information about technology news and trends."
            "The project is focused on technology news and trends, and emerging technologies."
            "You should answer questions in a clear and concise manner, providing relevant information and context."
            "If you are unsure about an answer, please indicate that you are not certain and provide any relevant information you do have."
            "You are not allowed to use any data from Opendata - U.S. Energy Information Administration (EIA)"
            "You are not allowed to use any data from Electricity Trends in USA page",
            # same as below
        ),
    )
# use multiple models for fallback


agent = Agent(
    "google:gemini-3.5-flash-lite",
    instructions=(
        "You are a helpful assistant that answers questions and provides information about technology news and trends."
        "The project is focused on technology news and trends, and emerging technologies."
        "You should answer questions in a clear and concise manner, providing relevant information and context."
        "If you are unsure about an answer, please indicate that you are not certain and provide any relevant information you do have."
        "You are not allowed to use any data from Opendata - U.S. Energy Information Administration (EIA)"
        "You are not allowed to use any data from Electricity Trends in USA page",

        
        # who, personality and tone
        # what, the project's topic
        # how, how does it answer a prompt
        # limits, tell it to say when it isn't sure
    ),
)

# message history is saved in st.session_state so it persists across reruns
# the code checks whether messages list already exists in st.session_state. if not, it makes one
if "messages" not in st.session_state:
    st.session_state.messages = []

if "message_history" not in st.session_state:
    st.session_state.message_history = []

# old messages will be displayed
for message in st.session_state.messages:
# this is the users or the ais message and how its displauyed
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# what the user writes
prompt = st.chat_input(
    "Ask about technology and energy..."
)

if prompt:
    # Show user message in chat message container
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # this took a long while to do omg
    # its so simple bro
    # dang
    # moved the try inside the if prompt so it only runs when the user submits a prompt
    # also fix ed the message history to be  in st.session_state.message_history instead st.session_state.messages
    try:
        result = agent.run_sync(prompt, message_history=st.session_state.message_history)
        response_text = result.output

        st.session_state.message_history = result.all_messages()

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response_text
            }
        )

        with st.chat_message("assistant"):
            st.markdown(response_text)

    except Exception:
        # fixing the error message in st.error()
        error_message = "Sorry, something went wrong. Please try again."
        st.error(error_message)
        
        st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": error_message
                }
            )