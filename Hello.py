import streamlit as st

# This info appears at the top of each .py page
st.set_page_config(
    # Shows up in the browser tab 
    page_title = "Streamlit App",
    # Shows up in the browser tab 
    page_icon = "👋",
    layout= "wide",
)

# display arguments in the app 
st.write ("Welcome to Streamlit App!")

# dedicated area on the left side of the application
st.sidebar.success("Select a demo above.")

st.markdown(
    """
    Streamlit is an open-source app framework built specifically for
    Machine Learning and Data Science projects.
    **👈 Select a demo from the sidebar** to see some examples
    of what Streamlit can do!
    ### Want to learn more?
    - Check out [streamlit.io](https://streamlit.io)
    - Jump into our [documentation](https://docs.streamlit.io)
    - Ask a question in our [community
        forums](https://discuss.streamlit.io)
    ### See more complex demos
    - Use a neural net to [analyze the Udacity Self-driving Car Image
        Dataset](https://github.com/streamlit/demo-self-driving)
    - Explore a [New York City rideshare dataset](https://github.com/streamlit/demo-uber-nyc-pickups)
"""
)

# For additional pages, inside pages folder, add 
# a new .py file prefix by a number indicating the order of files
# e.g. 1_page.py, 2_page.py etc.