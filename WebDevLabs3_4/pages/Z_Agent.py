# Lab 4: Agent page
# TODO: Rename this file to fit your page. Keep the number at the front.
#
# Your chatbot again, but now the agent can call your own Python functions as tools
# (see "Giving Your Agent Tools" on Canvas).
# It should:
#   - include at least 2 data-processing functions for your API, written by you, with type
#     hints and docstrings (the agent reads these to decide when to use each tool)
#   - include at least 2 extra tools, which you may build with help from AI. Base these tools
#     on the "cool things to do" in your Dream Project Plan (see "Building Tools for Your Plan" on Canvas)
#   - leave a comment on each tool, and any other code, that AI helped you write
#   - give your tools to a Pydantic AI Agent with tools=[...]
#   - use Streamlit's chat elements, remember the conversation, and use try/except
#   - show what the agent did: which tools it called, and a display of their results
#     (see "Displaying What the Agent Does" on Canvas)



import requests
import streamlit as st
from pydantic_ai import Agent, ModelRetry
from pydantic_ai.models.fallback import FallbackModel

# this shows the title in the browser tab not on the page itself it looks great tho
st.set_page_config(
    page_title="Energy & Technology Assistant",
    page_icon="⚡",
    layout="wide"
)
st.divider()

# Your tools go here (You must define your tools before your agent!):

API_KEY = st.secrets["EIA_API_KEY"]  # you were right before to store it in st.secrets sorry umar - i changed the other one to this too

def test_get(state: str) -> list: # the state is a string that returns a list
    """
    Get the last 2 years data of residential, commercial, or industrial electricity prices (cents per kWh) for one US state.
    Use this tool for any question about electricity prices, energy trends, or electricity data.
    If the user does not use a valid two-letter US state code, but provides a state name, the agent will determine the two-letter code and call this tool with it.
    """
    url = f"https://api.eia.gov/v2/electricity/retail-sales/data/?api_key={API_KEY}&frequency=monthly&data[]=price&facets[stateid][]={state}&sort[0][column]=period&sort[0][direction]=desc&length=24"
    response = requests.get(url)
    data = response.json()
    rows = data["response"]["data"]
    
    if len(rows) == 0:
        raise ModelRetry(f"No data found for '{state}'. Use a valid two-letter US state code.")

    return rows # this is the data that the agent will get from the API and return to the user

# based on the "cool things to do" in the dream project plan created by Angel
# AI generated the job and job description
def energy_career(interests: str) -> dict: # interests is a string that returns a dict.

    '''
    Recommends careers based on what the user is interested in, in their prompt or message history.
    If there is no information about the user's interests, the agent will ask the user for their interests and then call this tool.
    If the user asks for all careers, the agent will call this tool and return all careers.
    The agent will call this tool when the user asks about careers in relevant technological fields.
    Mention when you use this tool.
    '''
    jobs = {"Software Developer": "Builds and maintains software applications for users and businesses.",
            "Software Engineer": "Designs, develops, and tests software applications.",
            "Web Developer": "Creates and maintains websites and web applications.",
            "Mobile App Developer": "Develops mobile applications for iOS and Android platforms.",
            "Full-Stack Developer": "Works on both the frontend and backend of web applications.",
            "Front-End Developer": "Focuses on the visual aspects and user interface of websites and web applications.",
            "Back-End Developer": "Focuses on the server-side logic and integration of web applications.",
            "Game Developer": "Designs, develops, and tests video games.",
            "DevOps Engineer": "Works on the intersection of software development and IT operations.",
            "Cloud Engineer": "Designs, implements, and manages cloud computing solutions.",
            "Cloud Architect": "Designs and oversees the implementation of cloud computing strategies.",
            "Site Reliability Engineer": "Ensures the reliability and performance of web applications.",
            "Systems Administrator": "Manages and maintains computer systems and networks.",
            "Systems Analyst": "Analyzes and improves computer systems and processes.",
            "Network Engineer": "Designs and implements computer networks.",
            "Network Administrator": "Manages and maintains network infrastructure.",
            "Cybersecurity Analyst": "Protects computer systems and networks from cyber threats.",
            "Security Engineer": "Designs and implements security measures for computer systems and networks.",
            "Penetration Tester": "Tests the security of computer systems and networks by simulating cyber attacks.",
            "Digital Forensics Analyst": "Investigates digital evidence in legal cases.",
            "Data Analyst": "Interprets data to help organizations make informed decisions.",
            "Data Scientist": "Uses statistical methods to extract insights from data.",
            "Data Engineer": "Designs and implements data processing systems.",
            "Database Administrator": "Manages and maintains database systems.",
            "Database Developer": "Designs and develops database applications.",
            "Business Intelligence Analyst": "Analyzes business data to provide insights for decision-making.",
            "AI Engineer": "Designs and implements artificial intelligence solutions.",
            "Machine Learning Engineer": "Develops and deploys machine learning models.",
            "AI Research Scientist": "Conducts research to advance the field of artificial intelligence.",
            "Prompt Engineer": "Designs and optimizes prompts for AI models.",
            "Robotics Engineer": "Designs and builds robots and robotic systems.",
            "Computer Vision Engineer": "Develops algorithms for image and video analysis.",
            "UX Designer": "Designs user experiences for digital products.",
            "UI Designer": "Designs user interfaces for digital products.",
            "UX Researcher": "Conducts research to inform user experience design.",
            "Product Designer": "Designs products with a focus on user needs.",
            "Product Manager": "Manages the development and launch of products.",
            "Technical Product Manager": "Manages the technical aspects of product development.",
            "IT Support Specialist": "Provides technical support to users.",
            "IT Consultant": "Advises organizations on technology solutions.",
            "Technology Consultant": "Provides expert advice on technology strategies.",
            "Solutions Architect": "Designs solutions to meet business needs.",
            "Enterprise Architect": "Designs and oversees the implementation of enterprise-level technology architectures.",
            "Blockchain Developer": "Develops and maintains blockchain-based applications.",
            "AR/VR Developer": "Creates augmented and virtual reality experiences.",
            "Embedded Systems Engineer": "Designs and develops embedded systems for specialized applications.",
            "Internet of Things (IoT) Engineer": "Develops and maintains IoT solutions for connected devices.",
            "QA Tester": "Tests software applications to ensure they meet quality standards.",
            "QA Engineer": "Develops and implements quality assurance processes for software development.",
            "Automation Engineer": "Designs and implements automation solutions to improve efficiency.",
            "Technical Writer": "Creates technical documentation for software products and services.",
            "GIS Analyst": "Analyzes geographic data to support decision-making processes.",
            "Bioinformatics Specialist": "Applies computational methods to analyze biological data.",
            "Health Informatics Analyst": "Uses information technology to improve healthcare delivery.",
            "FinTech Developer": "Develops financial technology solutions.",
            "Quantitative Analyst": "Uses mathematical and statistical methods to analyze financial data.",
            "Technology Project Manager": "Manages technology projects from conception to completion."}

    interests = interests.lower()
    recommendations = {}

    for job, description in jobs.items():
        for word in interests.split():
            if word in job.lower() or word in description.lower():
                recommendations[job] = description
                break  # break to stop duplicates
    return recommendations

def average_calc(data: list) -> float:
    """
    Calculates the average electricity price from the data retrieved by test_get.
    Use this tool when the user asks for an average or typical electricity price

    Args:
        state: Two-letter US state code (e.g., "CA" for California, "TX" for Texas, etc.)
    """
    total_price = 0.0
    price_count = 0

    # AI helped write this function.
    for entry in data:
        price = entry["price"]

        if price is not None:
            total_price += float(price)
            price_count += 1

    if price_count == 0:
        raise ModelRetry("No valid electricity prices were found.")
    return round(total_price / price_count, 2)

def latest_month(state: str) -> list[dict]:
    """
    Finds the latest available month of electricity price data
    for a specified US state.

    Args:
        state: Two-letter US state code, such as GA or CA.

    Returns:
        A list of electricity records from the latest available month.
    """

    # Get the electricity records from the EIA API
    data = test_get(state)

    # Find all available periods
    periods = []

    for entry in data:
        if entry.get("period"):
            periods.append(entry["period"])

    #Checks if there are valid periods before max()
    if not periods:
        raise ModelRetry("No valid dates were found in the electricity data.")

    # Find the latest month
    latest_period = max(periods)

    # Keep only records from that month
    latest_data = []

    for entry in data:
        if entry.get("period") == latest_period:
            latest_data.append(entry)

    return latest_data

# based on the "cool things to do" in the dream project plan created by Angel
def aesthetica_builder(topic: str) -> str: # topic is a string that returns a string sorta
    """
    Finds an image from the images folder based on the prompt from the user. The image is displayed in the chat.
    If there is no image that matches the prompt, the agent will say "No matching image found." and will not display an image.
    The agent has the ability to call this tool when the user asks for an image related to their prompt or message history.
    The image changes based on the user's input. The agent will call this tool when the user asks for an image related to their prompt or message history.
    Mention when you use this tool.

    Args:
        topic: A word from the user's prompt or message history that is similar or equal to the name of an image in the images folder. The agent will use this word to find an image that matches the user's prompt or message history.
    """

    images = [
        "WebDevLabs3_4/images/coding.jpg",
        "WebDevLabs3_4/images/electronic_vehicles.jpg",
        "WebDevLabs3_4/images/energy.jpg",
        "WebDevLabs3_4/images/development.jpg",
        "WebDevLabs3_4/images/robotics.jpg",
        "WebDevLabs3_4/images/data.jpg",]

    for image in images:
        if topic.lower() in image.lower():
            return image

    return "No matching image found."


# Your agent goes here:

agent = Agent(
    FallbackModel("google:gemini-3.5-flash-lite","google:gemini-3.1-flash-lite", "google:gemini-3.8-flash"),
        tools=[test_get, energy_career, average_calc, latest_month, aesthetica_builder],
        instructions=(
            "You are a helpful assistant that answers questions and provides information about technology news and trends."
            "The project is focused on technology news and trends, and emerging technologies."
            "You should answer questions in a clear and concise manner, providing relevant information and context."
            "If you are unsure about an answer, please indicate that you are not certain and provide any relevant information you do have."
            "Mention when you use a tool and explain the data in simple language"
            "Use test_get to retrieve electricity data for a state. "
            "Use average_calc when users ask for average electricity prices."
            "Use latest_month when users ask for the latest available monthly electricity data."
            "Use energy_career for career recommendations."
            "Use aesthetica_builder when users request an image."
            "Explain tool results in simple language and mention when you use tools."
        ),
    )
# use multiple models for fallback


# message history is saved in st.session_state so it persists across reruns
# the code checks whether messages list already exists in st.session_state. if not, it makes one
if "messages" not in st.session_state:
    st.session_state.messages = []

if "message_history" not in st.session_state:
    st.session_state.message_history = []

if "tool_calls" not in st.session_state:
    st.session_state.tool_calls = {"calls": [], "results": []} # initialize tool_calls in session state


# Main dashboard layout
with st.container(border=True):
    st.title("⚡ Energy & Technology Assistant")
    st.caption(
        "Explore electricity prices, discover technology careers, "
        "and learn about emerging technologies."
    )

    # Create three columns for the main features
    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.subheader("⚡ Energy Data")
            st.write(
                "Explore electricity prices and monthly "
                "energy trends across US states."
            )

    with col2:
        with st.container(border=True):
            st.subheader("💻 Tech Careers")
            st.write(
                "Discover technology careers based on "
                "your interests."
            )

    with col3:
        with st.container(border=True):
            st.subheader("🖼️ Image Explorer")
            st.write(
                "Find images related to coding, robotics, "
                "energy, and technology."
            )

# Chat history container
# old messages will be displayed
for message in st.session_state.messages:
    # this is the users or the ais message and how its displauyed
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# what the user writes
prompt = st.chat_input(
    "Ask about electricity prices in Georgia (GA).."
)

# i reverted it so it shouldnt break now

# st.header("💡 Need ideas? Try these questions")
#     # but the stuff below here vvv theyre all fine
# left, right = st.columns(2)
# with left:
#     st.write("**Energy questions**")
#     st.write("- Get the latest electricity prices in Georgia.")
#     st.write("- Calculate the average price in California.")
#     st.write("- Show electricity data for Texas.")
# # actually i think its this whole section damn idk whats going on
# with right:
#     st.write("**Technology questions**")
#     st.write("- Recommend careers related to robotics.")
#     st.write("- Show me an image related to coding.")
#iss it still this section
# okay i'll see if it works now and submit
# no its more like the border around the chat doesn't really adhere to the user when it types
# like theres separation
# its still kind of broken but not as bad as before
# what the user writes

if prompt:
    # Show user message in chat message container
    st.session_state.tool_calls = {"calls": [], "results": []} # initialize tool_calls in session state
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        })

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
   
        tool_calls = []
        tool_results = []

        for msg in result.new_messages():
            for part in msg.parts:

                if part.part_kind == "tool-call":
                    tool_calls.append(
                        {
                            "tool": part.tool_name,
                            "arguments": part.args_as_dict()
                        })
                elif part.part_kind == "tool-return":
                    tool_results.append(
                        {
                            "tool": part.tool_name,
                            "content": part.content
                        })
                
        # deleted section in a sticky note
        # Add the tool calls to the session state so they can be displayed in the sidebar
        
        st.session_state.tool_calls = {"calls": tool_calls, "results": tool_results}

    except Exception as e:
        # fixing the error message in st.error()
        error_message = "Sorry, something went wrong. Please try again."
        # print(f"Error: {e}")  # Log the actual error for debugging purposes
        st.error(error_message)
        st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": error_message
                })
        
# this here is the main issue
with st.sidebar:
    st.header("Agent Activity")
    tab1, tab2 = st.tabs(["Steps", "Results"])
    whererun = st.session_state.tool_calls
    with tab1:
        with st.container(border=True):
            st.subheader("Tools Called")
            #if "tool_calls" in st.session_state:
                #for call in st.session_state.tool_calls:
                    #st.write(f"Tool: {call['tool']}")
                    #st.write(f"Arguments: {call['arguments']}")
            for call in whererun["calls"]:
                st.write(f"Tool: {call['tool']}")
                with st.expander("View Arguments"):
                    st.write(f"Arguments: {call['arguments']}")
    with tab2:

        with st.container(border=True):

            st.subheader("Tool Results")

            #if "aesthetica_tool" in st.session_state:
                #if st.session_state.aesthetica_builder_result != "No matching image found.":
                    #st.image(st.session_state.aesthetica_builder_result)
                #else:
                    #st.write("No matching image found.")

            #elif "test_tool" in st.session_state:
                #st.write("Electricity Data:")
                #st.table(st.session_state.test_result)

            #elif "average_tool" in st.session_state:
                #st.write("Average Electricity Price:")
                #st.table(st.session_state.average_calc_result)

            #elif "energy_tool" in st.session_state:
                #st.write("Career Recommendations:")
                #st.table(st.session_state.energy_result)

            for result in whererun["results"]: # key in whererun sessionstate saving results of calls
                if result["tool"] == "aesthetica_builder": #goes key: {key: value}
                    if result["content"] != "No matching image found.":
                        st.image(result["content"])
                    else:
                        st.write("No matching image found.")

                elif result["tool"] == "average_calc":
                    st.write("Average Electricity Price:")
                    st.metric(label="Price in cents/kWh", value=f"{result['content']:.2f}", border=True)

                elif result["tool"] == "test_get":
                    st.write("Electricity Data:")
                    with st.expander("View Electricity Records"):
                        st.table(result["content"])

                elif result["tool"] == "latest_month":
                    st.write("Latest Available Electricity Data:")
                    if len(result["content"]) > 0:
                        latest_period = result["content"][0]["period"]
                        st.write(f"Month: {latest_period}")

                        with st.expander("View Monthly Records"):
                            st.dataframe(result["content"])

                    else:
                        st.write("No data found.")


                elif result["tool"] == "energy_career":
                    st.write("Career Recommendations:")
                    if len(result["content"]) > 0:

                        with st.expander("View Career Recommendations"):
                            st.table(result["content"])
                    else:
                        st.write("No career recommendations found.")
