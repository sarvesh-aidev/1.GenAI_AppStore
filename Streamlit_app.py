import streamlit as st

# Set page configuration
st.set_page_config(page_title="GenAI WebApp Store", page_icon="✨", layout="wide")

# Sidebar content with profile icons and links
st.sidebar.markdown("<h2 style='color: #fff; font-family: Arial, sans-serif; font-size: 20px; padding: 20px 0;'>Profiles</h2>", unsafe_allow_html=True)
st.sidebar.markdown("""<hr style="border:1px solid #16a085">""", unsafe_allow_html=True)


# LinkedIn Profile (Button-like Link)
st.sidebar.markdown(
    """
    <a href="https://www.linkedin.com" target="_blank" class="sidebar-button">
        <img src="https://upload.wikimedia.org/wikipedia/commons/c/ca/LinkedIn_logo_initials.png" width="30" style="margin-right: 15px;">
        LinkedIn Profile
    </a>
    """, unsafe_allow_html=True)

# Medium Profile (Button-like Link)
st.sidebar.markdown(
    """
    <a href="https://www.medium.com" target="_blank" class="sidebar-button">
        <img src="https://cdn-icons-png.flaticon.com/512/5968/5968906.png" width="30" style="margin-right: 15px;">
        Medium Profile
    </a>
    """, unsafe_allow_html=True)

# GitHub Profile (Button-like Link)
st.sidebar.markdown(
    """
    <a href="https://www.github.com" target="_blank" class="sidebar-button">
        <img src="https://github.githubassets.com/images/modules/logos_page/GitHub-Mark.png" width="30" style="margin-right: 15px;">
        GitHub Profile
    </a>
    """, unsafe_allow_html=True)



# Divider for resources
# st.sidebar.markdown("<hr style='border: 1px solid #7f8c8d; margin-top: 25px;'>", unsafe_allow_html=True)
st.sidebar.markdown("""<hr style="border:1px solid #16a085">""", unsafe_allow_html=True)


# GenAI Resources Heading
st.sidebar.markdown("<h2 style='color: #fff; font-family: Arial, sans-serif; font-size: 20px; padding: 20px 0;'>GenAI Resources</h2>", unsafe_allow_html=True)

# GenAI Resources Links (Button-like Links)
st.sidebar.markdown(
    """
    <a href="https://www.somegenairesource.com/basics" class="sidebar-button">Resources to Learn Basics</a>
    <a href="https://www.somegenairesource.com/blogs" class="sidebar-button">GenAI Blogs to Implement</a>
    """, unsafe_allow_html=True)

# Custom CSS for sidebar and professional look
st.markdown(""" 
    <style>
        /* Sidebar Styling */
        .sidebar .sidebar-content {
            background-color: #2d3e50;  /* Dark Gray */
            color: white;
            padding: 25px;
            font-family: Arial, sans-serif;
            border-radius: 10px;
        }

        /* Button-like Links in Sidebar */
        .sidebar-button {
            font-size: 16px;
            padding: 12px 20px;
            border-radius: 8px;
            display: flex;
            align-items: center;
            text-decoration: none;
            color: white;
            background-color: #34495e; /* Dark Button Background */
            margin-bottom: 15px;
            transition: all 0.3s ease;
        }

        .sidebar-button:hover {
            background-color: #1abc9c; /* Teal Hover Effect */
            color: white;
            transform: scale(1.05); /* Slightly enlarge on hover */
        }

        /* Sidebar Title Styling */
        .sidebar h2 {
            font-size: 20px;
            margin-bottom: 15px;
            font-weight: bold;
        }

        hr {
            border: 0;
            border-top: 1px solid #7f8c8d;
        }

        /* Main title and tab styles */
        .main-title {
            font-size: 48px;
            font-weight: bold;
            color: #16a085;
            text-align: center;
            margin-top: 20px;
            margin-bottom: 40px;
        }

        .tab-title {
            font-size: 20px;
            font-weight: bold;
            color: #2c3e50;
            background-color: #ecf0f1;
            padding: 15px;
            border-radius: 10px;
            text-align: center;
            transition: background-color 0.3s ease;
            cursor: pointer;
            border: 2px solid #bdc3c7;
            box-shadow: 2px 2px 5px rgba(0, 0, 0, 0.1);
            margin-bottom: 15px;
        }

        .tab-title:hover {
            background-color: #1abc9c;
            color: white;
        }

    </style>
""", unsafe_allow_html=True)

# Title for the homepage
st.markdown('<h1 class="main-title">✨ GenAI WebApp Store ✨</h1>', unsafe_allow_html=True)

# Layout using Streamlit columns for left and right sections
col1, col2 = st.columns(2)
# Left side tabs in Column 1
with col1:
    st.markdown('''
    <div class="tab-title">
        <a href="https://chatwithllama2model.streamlit.app/" target="_blank" style="text-decoration:none;color:inherit;">
            Chat with LLama2 Model
        </a>
    </div>
    ''', unsafe_allow_html=True)

    st.markdown('''
    <div class="tab-title">
        <a href="https://geminimodellatest.streamlit.app/" target="_blank" style="text-decoration:none;color:inherit;">
            Latest Gemini Model 
        </a>
    </div>
    ''', unsafe_allow_html=True)

    st.markdown('''
    <div class="tab-title">
        <a href="https://backgroundremoverweb.streamlit.app/" target="_blank" style="text-decoration:none;color:inherit;">
            Professional Background Remover
        </a>
    </div>
    ''', unsafe_allow_html=True)

    st.markdown('''
    <div class="tab-title">
        <a href="https://imageresearcher.streamlit.app/" target="_blank" style="text-decoration:none;color:inherit;">
            Chat with Image Model
        </a>
    </div>
    ''', unsafe_allow_html=True)

# Right side tabs in Column 2
with col2:
    st.markdown('''
    <div class="tab-title">
        <a href="https://newsarticlegenerator.streamlit.app/" target="_blank" style="text-decoration:none;color:inherit;">
            Article Generator - Groq Model
        </a>
    </div>
    ''', unsafe_allow_html=True)

    st.markdown('''
    <div class="tab-title">
        <a href="YOUR_URL_FOR_LINKEDIN_POST_GENERATOR" target="_blank" style="text-decoration:none;color:inherit;">
            LinkedIn Post Content Generator - Groq Model
        </a>
    </div>
    ''', unsafe_allow_html=True)

    st.markdown('''
    <div class="tab-title">
        <a href="www.comingsoon.com" target="_blank" style="text-decoration:none;color:inherit;">
            Chat with Excel Sheets
        </a>
    </div>
    ''', unsafe_allow_html=True)

    st.markdown('''
    <div class="tab-title">
        <a href="https://texttoimagemodel.streamlit.app/" target="_blank" style="text-decoration:none;color:inherit;">
            Image Generator Using Text
        </a>
    </div>
    ''', unsafe_allow_html=True)

# Optional footer for additional styling or functionality (optional)
st.markdown(""" 
    <hr style="border:1px solid #16a085">
    <footer style="text-align:center; color: #7f8c8d;">
        <p>Powered by OpenAI , Google Gemini, Groq, Anthropic and Llama2 | © 2024 Sarvesh Udapurkar</p>
    </footer>
""", unsafe_allow_html=True)
