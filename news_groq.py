# # # # # # # # import nest_asyncio
# # # # # # # # from typing import Optional

# # # # # # # # import streamlit as st
# # # # # # # # from duckduckgo_search import DDGS

# # # # # # # # nest_asyncio.apply()
# # # # # # # # st.set_page_config(
# # # # # # # #     page_title="News Articles",
# # # # # # # #     page_icon=":orange_heart:",
# # # # # # # # )
# # # # # # # # st.title("Articles Generation Powered by Groq")


# # # # # # # # def truncate_text(text: str, words: int) -> str:
# # # # # # # #     return " ".join(text.split()[:words])

# # # # # # # # # Stub functions for get_article_summarizer and get_article_writer
# # # # # # # # def get_article_summarizer(model, length):
# # # # # # # #     class Summarizer:
# # # # # # # #         def run(self, text, stream=False):
# # # # # # # #             return f"Summarized {length} words from {text[:100]}..."
# # # # # # # #     return Summarizer()

# # # # # # # # def get_article_writer(model):
# # # # # # # #     class Writer:
# # # # # # # #         def run(self, article_draft):
# # # # # # # #             # Simulate writing article
# # # # # # # #             for i in range(0, len(article_draft), 100):
# # # # # # # #                 yield f"Writing... {article_draft[i:i+100]}"
# # # # # # # #     return Writer()

# # # # # # # # def main() -> None:
# # # # # # # #     # Get models
# # # # # # # #     summary_model = st.sidebar.selectbox(
# # # # # # # #         "Select Summary Model", options=["llama3-8b-8192", "mixtral-8x7b-32768", "llama3-70b-8192"]
# # # # # # # #     )
# # # # # # # #     if "summary_model" not in st.session_state:
# # # # # # # #         st.session_state["summary_model"] = summary_model
# # # # # # # #     elif st.session_state["summary_model"] != summary_model:
# # # # # # # #         st.session_state["summary_model"] = summary_model
# # # # # # # #         st.rerun()

# # # # # # # #     writer_model = st.sidebar.selectbox(
# # # # # # # #         "Select Writer Model", options=["llama3-70b-8192", "llama3-8b-8192", "mixtral-8x7b-32768"]
# # # # # # # #     )
# # # # # # # #     if "writer_model" not in st.session_state:
# # # # # # # #         st.session_state["writer_model"] = writer_model
# # # # # # # #     elif st.session_state["writer_model"] != writer_model:
# # # # # # # #         st.session_state["writer_model"] = writer_model
# # # # # # # #         st.rerun()

# # # # # # # #     # Checkboxes for research options
# # # # # # # #     st.sidebar.markdown("## Research Options")
# # # # # # # #     num_search_results = st.sidebar.slider(
# # # # # # # #         ":sparkles: Number of Search Results",
# # # # # # # #         min_value=3,
# # # # # # # #         max_value=20,
# # # # # # # #         value=7,
# # # # # # # #         help="Number of results to search for, note only the articles that can be read will be summarized.",
# # # # # # # #     )
# # # # # # # #     per_article_summary_length = st.sidebar.slider(
# # # # # # # #         ":sparkles: Length of Article Summaries",
# # # # # # # #         min_value=100,
# # # # # # # #         max_value=2000,
# # # # # # # #         value=800,
# # # # # # # #         step=100,
# # # # # # # #         help="Number of words per article summary",
# # # # # # # #     )
# # # # # # # #     news_summary_length = st.sidebar.slider(
# # # # # # # #         ":sparkles: Length of Draft",
# # # # # # # #         min_value=1000,
# # # # # # # #         max_value=10000,
# # # # # # # #         value=5000,
# # # # # # # #         step=100,
# # # # # # # #         help="Number of words in the draft article, this should fit the context length of the model.",
# # # # # # # #     )

# # # # # # # #     article_topic = st.text_input(
# # # # # # # #         ":spiral_calendar_pad: Enter a topic",
# # # # # # # #         value="Hashicorp IBM",
# # # # # # # #     )
# # # # # # # #     write_article = st.button("Generate Article")
# # # # # # # #     if write_article:
# # # # # # # #         news_results = []
# # # # # # # #         news_summary: Optional[str] = None
# # # # # # # #         with st.status("Reading News", expanded=False) as status:
# # # # # # # #             with st.container():
# # # # # # # #                 news_container = st.empty()
# # # # # # # #                 ddgs = DDGS()
# # # # # # # #                 results = ddgs.news(keywords=article_topic, max_results=num_search_results)
# # # # # # # #                 for r in results:
# # # # # # # #                     if "url" in r:
# # # # # # # #                         # Simulating fetching article data
# # # # # # # #                         article_data = {"text": f"Sample text from {r['url']}"}
# # # # # # # #                         if article_data and "text" in article_data:
# # # # # # # #                             r["text"] = article_data["text"]
# # # # # # # #                             news_results.append(r)
# # # # # # # #                             if news_results:
# # # # # # # #                                 news_container.write(news_results)
# # # # # # # #             if news_results:
# # # # # # # #                 news_container.write(news_results)
# # # # # # # #             status.update(label="News Search Complete", state="complete", expanded=False)

# # # # # # # #         if len(news_results) > 0:
# # # # # # # #             news_summary = ""
# # # # # # # #             with st.status("Summarizing News", expanded=False) as status:
# # # # # # # #                 article_summarizer = get_article_summarizer(model=summary_model, length=per_article_summary_length)
# # # # # # # #                 with st.container():
# # # # # # # #                     summary_container = st.empty()
# # # # # # # #                     for news_result in news_results:
# # # # # # # #                         news_summary += f"### {news_result['title']}\n\n"
# # # # # # # #                         news_summary += f"- Date: {news_result['date']}\n\n"
# # # # # # # #                         news_summary += f"- URL: {news_result['url']}\n\n"
# # # # # # # #                         news_summary += f"#### Introduction\n\n{news_result['body']}\n\n"

# # # # # # # #                         _summary: str = article_summarizer.run(news_result["text"], stream=False)
# # # # # # # #                         _summary_length = len(_summary.split())
# # # # # # # #                         if _summary_length > news_summary_length:
# # # # # # # #                             _summary = truncate_text(_summary, news_summary_length)
# # # # # # # #                         news_summary += "#### Summary\n\n"
# # # # # # # #                         news_summary += _summary
# # # # # # # #                         news_summary += "\n\n---\n\n"
# # # # # # # #                         if news_summary:
# # # # # # # #                             summary_container.markdown(news_summary)
# # # # # # # #                         if len(news_summary.split()) > news_summary_length:
# # # # # # # #                             break
# # # # # # # #                 if news_summary:
# # # # # # # #                     summary_container.markdown(news_summary)
# # # # # # # #                 status.update(label="News Summarization Complete", state="complete", expanded=False)

# # # # # # # #         if news_summary is None:
# # # # # # # #             st.write("Sorry could not find any news or web search results. Please try again.")
# # # # # # # #             return

# # # # # # # #         article_draft = ""
# # # # # # # #         article_draft += f"# Topic: {article_topic}\n\n"
# # # # # # # #         if news_summary:
# # # # # # # #             article_draft += "## Summary of News Articles\n\n"
# # # # # # # #             article_draft += f"This section provides a summary of the news articles about {article_topic}.\n\n"
# # # # # # # #             article_draft += "<news_summary>\n\n"
# # # # # # # #             article_draft += f"{news_summary}\n\n"
# # # # # # # #             article_draft += "</news_summary>\n\n"

# # # # # # # #         with st.status("Writing Draft", expanded=True) as status:
# # # # # # # #             with st.container():
# # # # # # # #                 draft_container = st.empty()
# # # # # # # #                 draft_container.markdown(article_draft)
# # # # # # # #             status.update(label="Draft Complete", state="complete", expanded=False)

# # # # # # # #         article_writer = get_article_writer(model=writer_model)
# # # # # # # #         with st.spinner("Writing Article..."):
# # # # # # # #             final_report = ""
# # # # # # # #             final_report_container = st.empty()
# # # # # # # #             for delta in article_writer.run(article_draft):
# # # # # # # #                 final_report += delta
# # # # # # # #                 final_report_container.markdown(final_report)

# # # # # # # #     st.sidebar.markdown("---")
# # # # # # # #     if st.sidebar.button("Restart"):
# # # # # # # #         st.rerun()


# # # # # # # # main()



# # # # # # # import nest_asyncio
# # # # # # # from typing import Optional
# # # # # # # import streamlit as st
# # # # # # # from duckduckgo_search import DDGS

# # # # # # # nest_asyncio.apply()
# # # # # # # st.set_page_config(
# # # # # # #     page_title="News Articles",
# # # # # # #     page_icon=":orange_heart:",
# # # # # # # )
# # # # # # # st.title("Articles Generation Powered by Groq")


# # # # # # # # Helper functions for summarizing and writing articles
# # # # # # # def get_article_summarizer(model, length):
# # # # # # #     class Summarizer:
# # # # # # #         def run(self, text, stream=False):
# # # # # # #             return f"Summarized {length} words from {text[:100]}..."
# # # # # # #     return Summarizer()

# # # # # # # def get_article_writer(model):
# # # # # # #     class Writer:
# # # # # # #         def run(self, article_draft):
# # # # # # #             # Simulate writing article in chunks
# # # # # # #             for i in range(0, len(article_draft), 100):
# # # # # # #                 yield f"Writing... {article_draft[i:i+100]}"
# # # # # # #     return Writer()


# # # # # # # def truncate_text(text: str, words: int) -> str:
# # # # # # #     return " ".join(text.split()[:words])


# # # # # # # def main() -> None:
# # # # # # #     # Sidebar: Select summary and writer models
# # # # # # #     summary_model = st.sidebar.selectbox(
# # # # # # #         "Select Summary Model", options=["llama3-8b-8192", "mixtral-8x7b-32768", "llama3-70b-8192"]
# # # # # # #     )
# # # # # # #     if "summary_model" not in st.session_state:
# # # # # # #         st.session_state["summary_model"] = summary_model
# # # # # # #     elif st.session_state["summary_model"] != summary_model:
# # # # # # #         st.session_state["summary_model"] = summary_model
# # # # # # #         st.rerun()

# # # # # # #     writer_model = st.sidebar.selectbox(
# # # # # # #         "Select Writer Model", options=["llama3-70b-8192", "llama3-8b-8192", "mixtral-8x7b-32768"]
# # # # # # #     )
# # # # # # #     if "writer_model" not in st.session_state:
# # # # # # #         st.session_state["writer_model"] = writer_model
# # # # # # #     elif st.session_state["writer_model"] != writer_model:
# # # # # # #         st.session_state["writer_model"] = writer_model
# # # # # # #         st.rerun()

# # # # # # #     # Research options in the sidebar
# # # # # # #     st.sidebar.markdown("## Research Options")
# # # # # # #     num_search_results = st.sidebar.slider(
# # # # # # #         ":sparkles: Number of Search Results",
# # # # # # #         min_value=3,
# # # # # # #         max_value=20,
# # # # # # #         value=7,
# # # # # # #         help="Number of results to search for. Only articles that can be read will be summarized.",
# # # # # # #     )
# # # # # # #     per_article_summary_length = st.sidebar.slider(
# # # # # # #         ":sparkles: Length of Article Summaries",
# # # # # # #         min_value=100,
# # # # # # #         max_value=2000,
# # # # # # #         value=800,
# # # # # # #         step=100,
# # # # # # #         help="Number of words per article summary.",
# # # # # # #     )
# # # # # # #     news_summary_length = st.sidebar.slider(
# # # # # # #         ":sparkles: Length of Draft",
# # # # # # #         min_value=1000,
# # # # # # #         max_value=10000,
# # # # # # #         value=5000,
# # # # # # #         step=100,
# # # # # # #         help="Number of words in the draft article.",
# # # # # # #     )

# # # # # # #     # Input topic
# # # # # # #     article_topic = st.text_input(
# # # # # # #         ":spiral_calendar_pad: Enter a topic",
# # # # # # #         value="Hashicorp IBM",
# # # # # # #     )
# # # # # # #     write_article = st.button("Generate Article")
    
# # # # # # #     if write_article:
# # # # # # #         news_results = []
# # # # # # #         news_summary: Optional[str] = None
# # # # # # #         with st.status("Reading News", expanded=False) as status:
# # # # # # #             with st.container():
# # # # # # #                 news_container = st.empty()
# # # # # # #                 ddgs = DDGS()
# # # # # # #                 results = ddgs.news(keywords=article_topic, max_results=num_search_results)
# # # # # # #                 for r in results:
# # # # # # #                     if "url" in r:
# # # # # # #                         # Simulating fetching article data
# # # # # # #                         article_data = {"text": f"Sample text from {r['url']}"}
# # # # # # #                         if article_data and "text" in article_data:
# # # # # # #                             r["text"] = article_data["text"]
# # # # # # #                             news_results.append(r)
# # # # # # #                             if news_results:
# # # # # # #                                 news_container.write(news_results)
# # # # # # #             if news_results:
# # # # # # #                 news_container.write(news_results)
# # # # # # #             status.update(label="News Search Complete", state="complete", expanded=False)

# # # # # # #         # Summarizing news articles
# # # # # # #         if len(news_results) > 0:
# # # # # # #             news_summary = ""
# # # # # # #             with st.status("Summarizing News", expanded=False) as status:
# # # # # # #                 article_summarizer = get_article_summarizer(model=summary_model, length=per_article_summary_length)
# # # # # # #                 with st.container():
# # # # # # #                     summary_container = st.empty()
# # # # # # #                     for news_result in news_results:
# # # # # # #                         news_summary += f"### {news_result['title']}\n\n"
# # # # # # #                         news_summary += f"- Date: {news_result['date']}\n\n"
# # # # # # #                         news_summary += f"- URL: {news_result['url']}\n\n"
# # # # # # #                         news_summary += f"#### Introduction\n\n{news_result['body']}\n\n"

# # # # # # #                         _summary: str = article_summarizer.run(news_result["text"], stream=False)
# # # # # # #                         _summary_length = len(_summary.split())
# # # # # # #                         if _summary_length > news_summary_length:
# # # # # # #                             _summary = truncate_text(_summary, news_summary_length)
# # # # # # #                         news_summary += "#### Summary\n\n"
# # # # # # #                         news_summary += _summary
# # # # # # #                         news_summary += "\n\n---\n\n"
# # # # # # #                         if news_summary:
# # # # # # #                             summary_container.markdown(news_summary)
# # # # # # #                         if len(news_summary.split()) > news_summary_length:
# # # # # # #                             break
# # # # # # #                 if news_summary:
# # # # # # #                     summary_container.markdown(news_summary)
# # # # # # #                 status.update(label="News Summarization Complete", state="complete", expanded=False)

# # # # # # #         if news_summary is None:
# # # # # # #             st.write("Sorry, could not find any news or web search results. Please try again.")
# # # # # # #             return

# # # # # # #         # Drafting the article
# # # # # # #         article_draft = ""
# # # # # # #         article_draft += f"# Topic: {article_topic}\n\n"
# # # # # # #         if news_summary:
# # # # # # #             article_draft += "## Summary of News Articles\n\n"
# # # # # # #             article_draft += f"This section provides a summary of the news articles about {article_topic}.\n\n"
# # # # # # #             article_draft += "<news_summary>\n\n"
# # # # # # #             article_draft += f"{news_summary}\n\n"
# # # # # # #             article_draft += "</news_summary>\n\n"

# # # # # # #         with st.status("Writing Draft", expanded=True) as status:
# # # # # # #             with st.container():
# # # # # # #                 draft_container = st.empty()
# # # # # # #                 draft_container.markdown(article_draft)
# # # # # # #             status.update(label="Draft Complete", state="complete", expanded=False)

# # # # # # #         # Writing the final article using the selected model
# # # # # # #         article_writer = get_article_writer(model=writer_model)
# # # # # # #         with st.spinner("Writing Article..."):
# # # # # # #             final_report = ""
# # # # # # #             final_report_container = st.empty()
# # # # # # #             for delta in article_writer.run(article_draft):
# # # # # # #                 final_report += delta
# # # # # # #                 final_report_container.markdown(final_report)

# # # # # # #     # Sidebar restart button
# # # # # # #     st.sidebar.markdown("---")
# # # # # # #     if st.sidebar.button("Restart"):
# # # # # # #         st.rerun()


# # # # # # # main()



# # # # # # import nest_asyncio
# # # # # # from typing import Optional
# # # # # # import streamlit as st
# # # # # # from duckduckgo_search import DDGS

# # # # # # # Apply changes for asynchronous operation
# # # # # # nest_asyncio.apply()

# # # # # # # Set page configuration for a cleaner and professional look
# # # # # # st.set_page_config(
# # # # # #     page_title="Professional Article Generator",
# # # # # #     page_icon=":pencil:",
# # # # # #     layout="wide",  # Use wide layout for a spacious look
# # # # # # )

# # # # # # # Set title with a sleek heading
# # # # # # st.title("📝 Professional Articles Generation Powered by Groq")

# # # # # # # Function for truncating text for summaries
# # # # # # def truncate_text(text: str, words: int) -> str:
# # # # # #     return " ".join(text.split()[:words])

# # # # # # # Function to simulate article summarization
# # # # # # def get_article_summarizer(model, length):
# # # # # #     class Summarizer:
# # # # # #         def run(self, text, stream=False):
# # # # # #             return f"Summarized {length} words from {text[:100]}..."
# # # # # #     return Summarizer()

# # # # # # # Function to simulate article writing
# # # # # # def get_article_writer(model):
# # # # # #     class Writer:
# # # # # #         def run(self, article_draft):
# # # # # #             # Simulate writing article in chunks
# # # # # #             for i in range(0, len(article_draft), 100):
# # # # # #                 yield f"Writing... {article_draft[i:i+100]}"
# # # # # #     return Writer()

# # # # # # def main() -> None:
# # # # # #     # Sidebar styling improvements
# # # # # #     st.sidebar.header("🔧 Settings")
# # # # # #     st.sidebar.markdown("Select models and research options")

# # # # # #     # Sidebar: Select summary and writer models
# # # # # #     summary_model = st.sidebar.selectbox(
# # # # # #         "Select Summary Model", options=["llama3-8b-8192", "mixtral-8x7b-32768", "llama3-70b-8192"], help="Choose your summary model"
# # # # # #     )
# # # # # #     if "summary_model" not in st.session_state:
# # # # # #         st.session_state["summary_model"] = summary_model
# # # # # #     elif st.session_state["summary_model"] != summary_model:
# # # # # #         st.session_state["summary_model"] = summary_model
# # # # # #         st.rerun()

# # # # # #     writer_model = st.sidebar.selectbox(
# # # # # #         "Select Writer Model", options=["llama3-70b-8192", "llama3-8b-8192", "mixtral-8x7b-32768"], help="Choose your writing model"
# # # # # #     )
# # # # # #     if "writer_model" not in st.session_state:
# # # # # #         st.session_state["writer_model"] = writer_model
# # # # # #     elif st.session_state["writer_model"] != writer_model:
# # # # # #         st.session_state["writer_model"] = writer_model
# # # # # #         st.rerun()

# # # # # #     # Research options in the sidebar
# # # # # #     st.sidebar.markdown("### Research Options")
# # # # # #     num_search_results = st.sidebar.slider(
# # # # # #         ":sparkles: Number of Search Results", min_value=3, max_value=20, value=7, help="Number of results to search for."
# # # # # #     )
# # # # # #     per_article_summary_length = st.sidebar.slider(
# # # # # #         ":sparkles: Length of Article Summaries", min_value=100, max_value=2000, value=800, step=100, help="Length of each article summary."
# # # # # #     )
# # # # # #     news_summary_length = st.sidebar.slider(
# # # # # #         ":sparkles: Length of Draft", min_value=1000, max_value=10000, value=5000, step=100, help="Total length of the draft article."
# # # # # #     )

# # # # # #     # Input topic
# # # # # #     article_topic = st.text_input(
# # # # # #         ":spiral_calendar_pad: Enter a topic", value="Hashicorp IBM", help="Enter the topic for article generation"
# # # # # #     )
# # # # # #     write_article = st.button("Generate Article", use_container_width=True)

# # # # # #     if write_article:
# # # # # #         news_results = []
# # # # # #         news_summary: Optional[str] = None
# # # # # #         with st.status("Reading News", expanded=False) as status:
# # # # # #             ddgs = DDGS()
# # # # # #             results = ddgs.news(keywords=article_topic, max_results=num_search_results)
# # # # # #             for r in results:
# # # # # #                 if "url" in r:
# # # # # #                     # Simulating fetching article data
# # # # # #                     article_data = {"text": f"Sample text from {r['url']}"}
# # # # # #                     if article_data and "text" in article_data:
# # # # # #                         r["text"] = article_data["text"]
# # # # # #                         news_results.append(r)

# # # # # #             status.update(label="News Search Complete", state="complete", expanded=False)

# # # # # #         # Summarizing news articles
# # # # # #         if len(news_results) > 0:
# # # # # #             news_summary = ""
# # # # # #             with st.status("Summarizing News", expanded=False) as status:
# # # # # #                 article_summarizer = get_article_summarizer(model=summary_model, length=per_article_summary_length)
# # # # # #                 for news_result in news_results:
# # # # # #                     news_summary += f"### {news_result['title']}\n\n"
# # # # # #                     news_summary += f"- Date: {news_result['date']}\n\n"
# # # # # #                     news_summary += f"- URL: {news_result['url']}\n\n"
# # # # # #                     news_summary += f"#### Introduction\n\n{news_result['body']}\n\n"

# # # # # #                     _summary: str = article_summarizer.run(news_result["text"], stream=False)
# # # # # #                     _summary_length = len(_summary.split())
# # # # # #                     if _summary_length > news_summary_length:
# # # # # #                         _summary = truncate_text(_summary, news_summary_length)
# # # # # #                     news_summary += "#### Summary\n\n"
# # # # # #                     news_summary += _summary
# # # # # #                     news_summary += "\n\n---\n\n"
# # # # # #                 status.update(label="News Summarization Complete", state="complete", expanded=False)

# # # # # #         if news_summary is None:
# # # # # #             st.write("Sorry, could not find any news or web search results. Please try again.")
# # # # # #             return

# # # # # #         # Drafting the article
# # # # # #         article_draft = f"# Topic: {article_topic}\n\n## Summary of News Articles\n\n{news_summary}"

# # # # # #         with st.status("Writing Draft", expanded=True) as status:
# # # # # #             draft_container = st.empty()
# # # # # #             draft_container.markdown(article_draft)
# # # # # #             status.update(label="Draft Complete", state="complete", expanded=False)

# # # # # #         # Writing the final article using the selected model
# # # # # #         article_writer = get_article_writer(model=writer_model)
# # # # # #         with st.spinner("Writing Article..."):
# # # # # #             final_report = ""
# # # # # #             final_report_container = st.empty()
# # # # # #             for delta in article_writer.run(article_draft):
# # # # # #                 final_report += delta
# # # # # #                 final_report_container.markdown(final_report)

# # # # # #     # Sidebar restart button
# # # # # #     st.sidebar.markdown("---")
# # # # # #     if st.sidebar.button("Restart", use_container_width=True):
# # # # # #         st.rerun()


# # # # # # # Run the main function
# # # # # # main()



# # # # # import nest_asyncio
# # # # # import requests
# # # # # from typing import Optional
# # # # # import streamlit as st
# # # # # from duckduckgo_search import DDGS
# # # # # from bs4 import BeautifulSoup

# # # # # # Apply changes for asynchronous operation
# # # # # nest_asyncio.apply()

# # # # # # Set page configuration for a cleaner and professional look
# # # # # st.set_page_config(
# # # # #     page_title="Professional Article Generator",
# # # # #     page_icon=":pencil:",
# # # # #     layout="wide",  # Use wide layout for a spacious look
# # # # # )

# # # # # # Set title with a sleek heading
# # # # # st.title("📝 Professional Articles Generation Powered by Groq")

# # # # # # Function for truncating text for summaries
# # # # # def truncate_text(text: str, words: int) -> str:
# # # # #     return " ".join(text.split()[:words])

# # # # # # Function to simulate article summarization
# # # # # def get_article_summarizer(model, length):
# # # # #     class Summarizer:
# # # # #         def run(self, text, stream=False):
# # # # #             return f"Summarized {length} words from {text[:100]}..."
# # # # #     return Summarizer()

# # # # # # Function to simulate article writing
# # # # # def get_article_writer(model):
# # # # #     class Writer:
# # # # #         def run(self, article_draft):
# # # # #             # Simulate writing article in chunks
# # # # #             for i in range(0, len(article_draft), 100):
# # # # #                 yield f"Writing... {article_draft[i:i+100]}"
# # # # #     return Writer()

# # # # # def fetch_article_content(url: str) -> Optional[str]:
# # # # #     """Function to fetch article content from a URL using BeautifulSoup."""
# # # # #     try:
# # # # #         response = requests.get(url)
# # # # #         soup = BeautifulSoup(response.content, 'html.parser')
# # # # #         # Assuming the article content is within <article> tags or <p> tags
# # # # #         paragraphs = soup.find_all(['p'])
# # # # #         article_text = "\n".join([para.get_text() for para in paragraphs])
# # # # #         return article_text
# # # # #     except Exception as e:
# # # # #         st.error(f"Error fetching content from {url}: {e}")
# # # # #         return None

# # # # # def main() -> None:
# # # # #     # Sidebar styling improvements
# # # # #     st.sidebar.header("🔧 Settings")
# # # # #     st.sidebar.markdown("Select models and research options")

# # # # #     # Sidebar: Select summary and writer models
# # # # #     summary_model = st.sidebar.selectbox(
# # # # #         "Select Summary Model", options=["llama3-8b-8192", "mixtral-8x7b-32768", "llama3-70b-8192"], help="Choose your summary model"
# # # # #     )
# # # # #     if "summary_model" not in st.session_state:
# # # # #         st.session_state["summary_model"] = summary_model
# # # # #     elif st.session_state["summary_model"] != summary_model:
# # # # #         st.session_state["summary_model"] = summary_model
# # # # #         st.rerun()

# # # # #     writer_model = st.sidebar.selectbox(
# # # # #         "Select Writer Model", options=["llama3-70b-8192", "llama3-8b-8192", "mixtral-8x7b-32768"], help="Choose your writing model"
# # # # #     )
# # # # #     if "writer_model" not in st.session_state:
# # # # #         st.session_state["writer_model"] = writer_model
# # # # #     elif st.session_state["writer_model"] != writer_model:
# # # # #         st.session_state["writer_model"] = writer_model
# # # # #         st.rerun()

# # # # #     # Research options in the sidebar
# # # # #     st.sidebar.markdown("### Research Options")
# # # # #     num_search_results = st.sidebar.slider(
# # # # #         ":sparkles: Number of Search Results", min_value=3, max_value=20, value=7, help="Number of results to search for."
# # # # #     )
# # # # #     per_article_summary_length = st.sidebar.slider(
# # # # #         ":sparkles: Length of Article Summaries", min_value=100, max_value=2000, value=800, step=100, help="Number of words per article summary."
# # # # #     )
# # # # #     news_summary_length = st.sidebar.slider(
# # # # #         ":sparkles: Length of Draft", min_value=1000, max_value=10000, value=5000, step=100, help="Total length of the draft article."
# # # # #     )

# # # # #     # Input topic
# # # # #     article_topic = st.text_input(
# # # # #         ":spiral_calendar_pad: Enter a topic", value="Hashicorp IBM", help="Enter the topic for article generation"
# # # # #     )
# # # # #     write_article = st.button("Generate Article", use_container_width=True)

# # # # #     if write_article:
# # # # #         news_results = []
# # # # #         news_summary: Optional[str] = None
# # # # #         with st.status("Reading News", expanded=False) as status:
# # # # #             with st.container():
# # # # #                 news_container = st.empty()
# # # # #                 ddgs = DDGS()
# # # # #                 results = ddgs.news(keywords=article_topic, max_results=num_search_results)
# # # # #                 for r in results:
# # # # #                     if "url" in r:
# # # # #                         article_text = fetch_article_content(r["url"])
# # # # #                         if article_text:
# # # # #                             r["text"] = article_text
# # # # #                             news_results.append(r)
# # # # #                 if news_results:
# # # # #                     news_container.write(news_results)
# # # # #             status.update(label="News Search Complete", state="complete", expanded=False)

# # # # #         if len(news_results) > 0:
# # # # #             news_summary = ""
# # # # #             with st.status("Summarizing News", expanded=False) as status:
# # # # #                 article_summarizer = get_article_summarizer(model=summary_model, length=per_article_summary_length)
# # # # #                 with st.container():
# # # # #                     summary_container = st.empty()
# # # # #                     for news_result in news_results:
# # # # #                         news_summary += f"### {news_result['title']}\n\n"
# # # # #                         news_summary += f"- Date: {news_result['date']}\n\n"
# # # # #                         news_summary += f"- URL: {news_result['url']}\n\n"
# # # # #                         news_summary += f"#### Introduction\n\n{news_result['body']}\n\n"

# # # # #                         _summary: str = article_summarizer.run(news_result["text"], stream=False)
# # # # #                         _summary_length = len(_summary.split())
# # # # #                         if _summary_length > news_summary_length:
# # # # #                             _summary = truncate_text(_summary, news_summary_length)
# # # # #                             st.write(f"Truncated summary for {news_result['title']} to {news_summary_length} words.")
# # # # #                         news_summary += "#### Summary\n\n"
# # # # #                         news_summary += _summary
# # # # #                         news_summary += "\n\n---\n\n"
# # # # #                     summary_container.markdown(news_summary)
# # # # #                 status.update(label="News Summarization Complete", state="complete", expanded=False)

# # # # #         if not news_summary:
# # # # #             st.write("Sorry, could not find any news or web search results. Please try again.")
# # # # #             return

# # # # #         # Drafting the article
# # # # #         article_draft = f"# Topic: {article_topic}\n\n"
# # # # #         if news_summary:
# # # # #             article_draft += "## Summary of News Articles\n\n"
# # # # #             article_draft += f"This section provides a summary of the news articles about {article_topic}.\n\n"
# # # # #             article_draft += f"{news_summary}\n\n"

# # # # #         with st.status("Writing Draft", expanded=True) as status:
# # # # #             with st.container():
# # # # #                 draft_container = st.empty()
# # # # #                 draft_container.markdown(article_draft)
# # # # #             status.update(label="Draft Complete", state="complete", expanded=False)

# # # # #         article_writer = get_article_writer(model=writer_model)
# # # # #         with st.spinner("Writing Article..."):
# # # # #             final_report = ""
# # # # #             final_report_container = st.empty()
# # # # #             for delta in article_writer.run(article_draft):
# # # # #                 final_report += delta
# # # # #                 final_report_container.markdown(final_report)

# # # # #     # Sidebar restart button
# # # # #     st.sidebar.markdown("---")
# # # # #     if st.sidebar.button("Restart", use_container_width=True):
# # # # #         st.rerun()


# # # # # # Run the main function
# # # # # main()



# # # # import nest_asyncio
# # # # import requests
# # # # from typing import Optional
# # # # import streamlit as st
# # # # from duckduckgo_search import DDGS
# # # # from bs4 import BeautifulSoup

# # # # # Apply changes for asynchronous operation
# # # # nest_asyncio.apply()

# # # # # Set page configuration for a cleaner and professional look
# # # # st.set_page_config(
# # # #     page_title="Professional Article Generator",
# # # #     page_icon=":pencil:",
# # # #     layout="wide",  # Use wide layout for a spacious look
# # # # )

# # # # # Set title with a sleek heading
# # # # st.title("📝 Professional Articles Generation Powered by Groq")

# # # # # Function for truncating text for summaries
# # # # def truncate_text(text: str, words: int) -> str:
# # # #     return " ".join(text.split()[:words])

# # # # # Function to simulate article summarization
# # # # def get_article_summarizer(model, length):
# # # #     class Summarizer:
# # # #         def run(self, text, stream=False):
# # # #             return f"Summarized {length} words from {text[:100]}..."
# # # #     return Summarizer()

# # # # # Function to simulate article writing
# # # # def get_article_writer(model):
# # # #     class Writer:
# # # #         def run(self, article_draft):
# # # #             # Simulate writing article in chunks
# # # #             for i in range(0, len(article_draft), 100):
# # # #                 yield f"Writing... {article_draft[i:i+100]}"
# # # #     return Writer()

# # # # def fetch_article_content(url: str) -> Optional[str]:
# # # #     """Function to fetch article content from a URL using BeautifulSoup."""
# # # #     try:
# # # #         response = requests.get(url)
# # # #         soup = BeautifulSoup(response.content, 'html.parser')
# # # #         # Assuming the article content is within <article> tags or <p> tags
# # # #         paragraphs = soup.find_all(['p'])
# # # #         article_text = "\n".join([para.get_text() for para in paragraphs])
# # # #         return article_text
# # # #     except Exception as e:
# # # #         st.error(f"Error fetching content from {url}: {e}")
# # # #         return None

# # # # def main() -> None:
# # # #     # Sidebar styling improvements
# # # #     st.sidebar.header("🔧 Settings")
# # # #     st.sidebar.markdown("Select models and research options")

# # # #     # Sidebar: Select summary and writer models
# # # #     summary_model = st.sidebar.selectbox(
# # # #         "Select Summary Model", options=["llama3-8b-8192", "mixtral-8x7b-32768", "llama3-70b-8192"], help="Choose your summary model"
# # # #     )
# # # #     if "summary_model" not in st.session_state:
# # # #         st.session_state["summary_model"] = summary_model
# # # #     elif st.session_state["summary_model"] != summary_model:
# # # #         st.session_state["summary_model"] = summary_model
# # # #         st.rerun()

# # # #     writer_model = st.sidebar.selectbox(
# # # #         "Select Writer Model", options=["llama3-70b-8192", "llama3-8b-8192", "mixtral-8x7b-32768"], help="Choose your writing model"
# # # #     )
# # # #     if "writer_model" not in st.session_state:
# # # #         st.session_state["writer_model"] = writer_model
# # # #     elif st.session_state["writer_model"] != writer_model:
# # # #         st.session_state["writer_model"] = writer_model
# # # #         st.rerun()

# # # #     # Research options in the sidebar
# # # #     st.sidebar.markdown("### Research Options")
# # # #     num_search_results = st.sidebar.slider(
# # # #         ":sparkles: Number of Search Results", min_value=3, max_value=20, value=7, help="Number of results to search for."
# # # #     )
# # # #     per_article_summary_length = st.sidebar.slider(
# # # #         ":sparkles: Length of Article Summaries", min_value=100, max_value=2000, value=800, step=100, help="Number of words per article summary."
# # # #     )
# # # #     news_summary_length = st.sidebar.slider(
# # # #         ":sparkles: Length of Draft", min_value=1000, max_value=10000, value=5000, step=100, help="Total length of the draft article."
# # # #     )

# # # #     # Input topic
# # # #     article_topic = st.text_input(
# # # #         ":spiral_calendar_pad: Enter a topic", value="Hashicorp IBM", help="Enter the topic for article generation"
# # # #     )
# # # #     write_article = st.button("Generate Article", use_container_width=True)

# # # #     if write_article:
# # # #         news_results = []
# # # #         news_summary: Optional[str] = None
# # # #         with st.status("Reading News", expanded=False) as status:
# # # #             with st.container():
# # # #                 news_container = st.empty()
# # # #                 ddgs = DDGS()
# # # #                 results = ddgs.news(keywords=article_topic, max_results=num_search_results)
# # # #                 for r in results:
# # # #                     if "url" in r:
# # # #                         article_text = fetch_article_content(r["url"])
# # # #                         if article_text:
# # # #                             r["text"] = article_text
# # # #                             news_results.append(r)
# # # #                 if news_results:
# # # #                     news_container.write(news_results)
# # # #             status.update(label="News Search Complete", state="complete", expanded=False)

# # # #         if len(news_results) > 0:
# # # #             news_summary = ""
# # # #             with st.status("Summarizing News", expanded=False) as status:
# # # #                 article_summarizer = get_article_summarizer(model=summary_model, length=per_article_summary_length)
# # # #                 with st.container():
# # # #                     summary_container = st.empty()
# # # #                     for news_result in news_results:
# # # #                         news_summary += f"### {news_result['title']}\n\n"
# # # #                         news_summary += f"- Date: {news_result['date']}\n\n"
# # # #                         news_summary += f"- URL: {news_result['url']}\n\n"
# # # #                         news_summary += f"#### Introduction\n\n{news_result['body']}\n\n"

# # # #                         _summary: str = article_summarizer.run(news_result["text"], stream=False)
# # # #                         _summary_length = len(_summary.split())
# # # #                         if _summary_length > news_summary_length:
# # # #                             _summary = truncate_text(_summary, news_summary_length)
# # # #                             st.write(f"Truncated summary for {news_result['title']} to {news_summary_length} words.")
# # # #                         news_summary += "#### Summary\n\n"
# # # #                         news_summary += _summary
# # # #                         news_summary += "\n\n---\n\n"
# # # #                     summary_container.markdown(news_summary)
# # # #                 status.update(label="News Summarization Complete", state="complete", expanded=False)

# # # #         if not news_summary:
# # # #             st.write("Sorry, could not find any news or web search results. Please try again.")
# # # #             return

# # # #         # Drafting the article
# # # #         article_draft = f"# Topic: {article_topic}\n\n"
# # # #         if news_summary:
# # # #             article_draft += "## Summary of News Articles\n\n"
# # # #             article_draft += f"This section provides a summary of the news articles about {article_topic}.\n\n"
# # # #             article_draft += f"{news_summary}\n\n"

# # # #         with st.status("Writing Draft", expanded=True) as status:
# # # #             with st.container():
# # # #                 draft_container = st.empty()
# # # #                 draft_container.markdown(article_draft)
# # # #             status.update(label="Draft Complete", state="complete", expanded=False)

# # # #         article_writer = get_article_writer(model=writer_model)
# # # #         with st.spinner("Writing Article..."):
# # # #             final_report = ""
# # # #             final_report_container = st.empty()
# # # #             for delta in article_writer.run(article_draft):
# # # #                 final_report += delta
# # # #                 final_report_container.markdown(final_report)

# # # #     # Sidebar restart button
# # # #     st.sidebar.markdown("---")
# # # #     if st.sidebar.button("Restart", use_container_width=True):
# # # #         st.rerun()


# # # # # Run the main function
# # # # main()



# # # import nest_asyncio
# # # import requests
# # # from typing import Optional
# # # import streamlit as st
# # # from duckduckgo_search import DDGS
# # # from bs4 import BeautifulSoup

# # # # Apply changes for asynchronous operation
# # # nest_asyncio.apply()

# # # # Set page configuration for a cleaner and professional look
# # # st.set_page_config(
# # #     page_title="Professional News Article Generator",
# # #     page_icon=":pencil:",
# # #     layout="wide",  # Use wide layout for a spacious look
# # # )

# # # # Set title with a sleek heading
# # # st.title("📝 Professional News Article Generator")

# # # # Function for truncating text for summaries
# # # def truncate_text(text: str, words: int) -> str:
# # #     return " ".join(text.split()[:words])

# # # # Function to simulate article summarization
# # # def get_article_summarizer(model, length):
# # #     class Summarizer:
# # #         def run(self, text, stream=False):
# # #             return f"Summarized {length} words from {text[:100]}..."
# # #     return Summarizer()

# # # # Function to simulate article writing
# # # def get_article_writer(model):
# # #     class Writer:
# # #         def run(self, article_draft):
# # #             # Simulate writing article in chunks
# # #             for i in range(0, len(article_draft), 100):
# # #                 yield f"Writing... {article_draft[i:i+100]}"
# # #     return Writer()

# # # def fetch_article_content(url: str) -> Optional[str]:
# # #     """Function to fetch article content from a URL using BeautifulSoup."""
# # #     try:
# # #         response = requests.get(url)
# # #         soup = BeautifulSoup(response.content, 'html.parser')
# # #         # Assuming the article content is within <article> tags or <p> tags
# # #         paragraphs = soup.find_all(['p'])
# # #         article_text = "\n".join([para.get_text() for para in paragraphs])
# # #         return article_text
# # #     except Exception as e:
# # #         st.error(f"Error fetching content from {url}: {e}")
# # #         return None

# # # def main() -> None:
# # #     # Sidebar styling improvements
# # #     st.sidebar.header("🔧 Settings")
# # #     st.sidebar.markdown("Select models and customize your news article generation.")

# # #     # Sidebar: Select summary and writer models
# # #     summary_model = st.sidebar.selectbox(
# # #         "Select Summary Model", options=["llama3-8b-8192", "mixtral-8x7b-32768", "llama3-70b-8192"], help="Choose your summary model"
# # #     )
# # #     if "summary_model" not in st.session_state:
# # #         st.session_state["summary_model"] = summary_model
# # #     elif st.session_state["summary_model"] != summary_model:
# # #         st.session_state["summary_model"] = summary_model
# # #         st.rerun()

# # #     writer_model = st.sidebar.selectbox(
# # #         "Select Writer Model", options=["llama3-70b-8192", "llama3-8b-8192", "mixtral-8x7b-32768"], help="Choose your writing model"
# # #     )
# # #     if "writer_model" not in st.session_state:
# # #         st.session_state["writer_model"] = writer_model
# # #     elif st.session_state["writer_model"] != writer_model:
# # #         st.session_state["writer_model"] = writer_model
# # #         st.rerun()

# # #     # Research options in the sidebar
# # #     st.sidebar.markdown("### Research Options")
# # #     num_search_results = st.sidebar.slider(
# # #         ":sparkles: Number of Search Results", min_value=3, max_value=20, value=7, help="Number of results to search for."
# # #     )
# # #     per_article_summary_length = st.sidebar.slider(
# # #         ":sparkles: Length of Article Summaries", min_value=100, max_value=2000, value=800, step=100, help="Number of words per article summary."
# # #     )
# # #     news_summary_length = st.sidebar.slider(
# # #         ":sparkles: Length of Draft", min_value=1000, max_value=10000, value=5000, step=100, help="Total length of the draft article."
# # #     )

# # #     # Input topic
# # #     article_topic = st.text_input(
# # #         ":spiral_calendar_pad: Enter a topic", value="Hashicorp IBM", help="Enter the topic for article generation"
# # #     )
# # #     write_article = st.button("Generate Article", use_container_width=True)

# # #     if write_article:
# # #         news_results = []
# # #         news_summary: Optional[str] = None
# # #         with st.status("Reading News", expanded=False) as status:
# # #             with st.container():
# # #                 news_container = st.empty()
# # #                 ddgs = DDGS()
# # #                 results = ddgs.news(keywords=article_topic, max_results=num_search_results)
# # #                 for r in results:
# # #                     if "url" in r:
# # #                         article_text = fetch_article_content(r["url"])
# # #                         if article_text:
# # #                             r["text"] = article_text
# # #                             news_results.append(r)
# # #                 if news_results:
# # #                     news_container.write(news_results)
# # #             status.update(label="News Search Complete", state="complete", expanded=False)

# # #         if len(news_results) > 0:
# # #             news_summary = ""
# # #             with st.status("Summarizing News", expanded=False) as status:
# # #                 article_summarizer = get_article_summarizer(model=summary_model, length=per_article_summary_length)
# # #                 with st.container():
# # #                     summary_container = st.empty()
# # #                     for news_result in news_results:
# # #                         news_summary += f"### {news_result['title']}\n\n"
# # #                         news_summary += f"- Date: {news_result['date']}\n\n"
# # #                         news_summary += f"- URL: {news_result['url']}\n\n"
# # #                         news_summary += f"#### Introduction\n\n{news_result['body']}\n\n"

# # #                         _summary: str = article_summarizer.run(news_result["text"], stream=False)
# # #                         _summary_length = len(_summary.split())
# # #                         if _summary_length > news_summary_length:
# # #                             _summary = truncate_text(_summary, news_summary_length)
# # #                             st.write(f"Truncated summary for {news_result['title']} to {news_summary_length} words.")
# # #                         news_summary += "#### Summary\n\n"
# # #                         news_summary += _summary
# # #                         news_summary += "\n\n---\n\n"
# # #                     summary_container.markdown(news_summary)
# # #                 status.update(label="News Summarization Complete", state="complete", expanded=False)

# # #         if not news_summary:
# # #             st.write("Sorry, could not find any news or web search results. Please try again.")
# # #             return

# # #         # Drafting the article
# # #         article_draft = f"# Topic: {article_topic}\n\n"
# # #         if news_summary:
# # #             article_draft += "## Summary of News Articles\n\n"
# # #             article_draft += f"This section provides a summary of the news articles about {article_topic}.\n\n"
# # #             article_draft += f"{news_summary}\n\n"

# # #         with st.status("Writing Draft", expanded=True) as status:
# # #             with st.container():
# # #                 draft_container = st.empty()
# # #                 draft_container.markdown(article_draft)
# # #             status.update(label="Draft Complete", state="complete", expanded=False)

# # #         article_writer = get_article_writer(model=writer_model)
# # #         with st.spinner("Writing Article..."):
# # #             final_report = ""
# # #             final_report_container = st.empty()
# # #             for delta in article_writer.run(article_draft):
# # #                 final_report += delta
# # #                 final_report_container.markdown(final_report)

# # #     # Sidebar restart button
# # #     st.sidebar.markdown("---")
# # #     if st.sidebar.button("Restart", use_container_width=True):
# # #         st.rerun()


# # # # Run the main function
# # # main()



# # import nest_asyncio
# # import requests
# # from typing import Optional
# # import streamlit as st
# # from duckduckgo_search import DDGS
# # from bs4 import BeautifulSoup

# # # Apply changes for asynchronous operation
# # nest_asyncio.apply()

# # # Set page configuration for a cleaner and professional look
# # st.set_page_config(
# #     page_title="Professional News Article Generator",
# #     page_icon=":pencil:",
# #     layout="wide",  # Use wide layout for a spacious look
# # )

# # # Set title with a sleek heading
# # st.title("📝 Professional News Article Generator")

# # # Function for truncating text for summaries
# # def truncate_text(text: str, words: int) -> str:
# #     return " ".join(text.split()[:words])

# # # Function to simulate article summarization
# # def get_article_summarizer(model, length):
# #     class Summarizer:
# #         def run(self, text, stream=False):
# #             return f"Summarized {length} words from {text[:100]}..."
# #     return Summarizer()

# # # Function to simulate article writing
# # def get_article_writer(model):
# #     class Writer:
# #         def run(self, article_draft):
# #             # Simulate writing article in chunks
# #             for i in range(0, len(article_draft), 100):
# #                 yield f"Writing... {article_draft[i:i+100]}"
# #     return Writer()

# # def fetch_article_content(url: str) -> Optional[str]:
# #     """Function to fetch article content from a URL using BeautifulSoup."""
# #     try:
# #         response = requests.get(url)
# #         soup = BeautifulSoup(response.content, 'html.parser')
# #         # Assuming the article content is within <article> tags or <p> tags
# #         paragraphs = soup.find_all(['p'])
# #         article_text = "\n".join([para.get_text() for para in paragraphs])
# #         return article_text
# #     except Exception as e:
# #         st.error(f"Error fetching content from {url}: {e}")
# #         return None

# # def main() -> None:
# #     # Sidebar styling improvements
# #     st.sidebar.header("🔧 Settings")
# #     st.sidebar.markdown("Select models and customize your news article generation.")

# #     # Sidebar: Select summary and writer models
# #     summary_model = st.sidebar.selectbox(
# #         "Select Summary Model", options=["llama3-8b-8192", "mixtral-8x7b-32768", "llama3-70b-8192"], help="Choose your summary model"
# #     )
# #     if "summary_model" not in st.session_state:
# #         st.session_state["summary_model"] = summary_model
# #     elif st.session_state["summary_model"] != summary_model:
# #         st.session_state["summary_model"] = summary_model
# #         st.rerun()

# #     writer_model = st.sidebar.selectbox(
# #         "Select Writer Model", options=["llama3-70b-8192", "llama3-8b-8192", "mixtral-8x7b-32768"], help="Choose your writing model"
# #     )
# #     if "writer_model" not in st.session_state:
# #         st.session_state["writer_model"] = writer_model
# #     elif st.session_state["writer_model"] != writer_model:
# #         st.session_state["writer_model"] = writer_model
# #         st.rerun()

# #     # Research options in the sidebar
# #     st.sidebar.markdown("### Research Options")
# #     num_search_results = st.sidebar.slider(
# #         ":sparkles: Number of Search Results", min_value=3, max_value=20, value=7, help="Number of results to search for."
# #     )
# #     per_article_summary_length = st.sidebar.slider(
# #         ":sparkles: Length of Article Summaries", min_value=100, max_value=2000, value=800, step=100, help="Number of words per article summary."
# #     )
# #     news_summary_length = st.sidebar.slider(
# #         ":sparkles: Length of Draft", min_value=1000, max_value=10000, value=5000, step=100, help="Total length of the draft article."
# #     )

# #     # Input topic
# #     article_topic = st.text_input(
# #         ":spiral_calendar_pad: Enter a topic", value="Hashicorp IBM", help="Enter the topic for article generation"
# #     )
# #     write_article = st.button("Generate Article", use_container_width=True)

# #     if write_article:
# #         news_results = []
# #         news_summary: Optional[str] = None
# #         with st.status("Reading News", expanded=False) as status:
# #             with st.container():
# #                 news_container = st.empty()
# #                 ddgs = DDGS()
# #                 results = ddgs.news(keywords=article_topic, max_results=num_search_results)
# #                 for r in results:
# #                     if "url" in r:
# #                         article_text = fetch_article_content(r["url"])
# #                         if article_text:
# #                             r["text"] = article_text
# #                             news_results.append(r)
# #                 if news_results:
# #                     news_container.write(news_results)
# #             status.update(label="News Search Complete", state="complete", expanded=False)

# #         if len(news_results) > 0:
# #             news_summary = ""
# #             with st.status("Summarizing News", expanded=False) as status:
# #                 article_summarizer = get_article_summarizer(model=summary_model, length=per_article_summary_length)
# #                 with st.container():
# #                     summary_container = st.empty()
# #                     for news_result in news_results:
# #                         news_summary += f"### {news_result['title']}\n\n"
# #                         news_summary += f"- Date: {news_result['date']}\n\n"
# #                         news_summary += f"- URL: {news_result['url']}\n\n"
# #                         news_summary += f"#### Introduction\n\n{news_result['body']}\n\n"

# #                         _summary: str = article_summarizer.run(news_result["text"], stream=False)
# #                         _summary_length = len(_summary.split())
# #                         if _summary_length > news_summary_length:
# #                             _summary = truncate_text(_summary, news_summary_length)
# #                             st.write(f"Truncated summary for {news_result['title']} to {news_summary_length} words.")
# #                         news_summary += "#### Summary\n\n"
# #                         news_summary += _summary
# #                         news_summary += "\n\n---\n\n"
# #                     summary_container.markdown(news_summary)
# #                 status.update(label="News Summarization Complete", state="complete", expanded=False)

# #         if not news_summary:
# #             st.write("Sorry, could not find any news or web search results. Please try again.")
# #             return

# #         # Drafting the article
# #         article_draft = f"# Topic: {article_topic}\n\n"
# #         if news_summary:
# #             article_draft += "## Summary of News Articles\n\n"
# #             article_draft += f"This section provides a summary of the news articles about {article_topic}.\n\n"
# #             article_draft += f"{news_summary}\n\n"

# #         with st.status("Writing Draft", expanded=True) as status:
# #             with st.container():
# #                 draft_container = st.empty()
# #                 draft_container.markdown(article_draft)
# #             status.update(label="Draft Complete", state="complete", expanded=False)

# #         article_writer = get_article_writer(model=writer_model)
# #         with st.spinner("Writing Article..."):
# #             final_report = ""
# #             final_report_container = st.empty()
# #             for delta in article_writer.run(article_draft):
# #                 final_report += delta
# #                 final_report_container.markdown(final_report)

# #     # Sidebar restart button
# #     st.sidebar.markdown("---")
# #     if st.sidebar.button("Restart", use_container_width=True):
# #         st.rerun()


# # # Run the main function
# # main()

# import nest_asyncio
# import requests
# from typing import Optional
# import streamlit as st
# from duckduckgo_search import DDGS
# from bs4 import BeautifulSoup

# # Apply changes for asynchronous operation
# nest_asyncio.apply()

# # Set the configuration for the Streamlit app
# st.set_page_config(
#     page_title="Professional News Article Generator",
#     page_icon=":pencil:",
#     layout="wide"  # Use a wide layout for a spacious interface
# )

# # Title and Description
# st.title("📝 Professional News Article Generator")
# st.write("Generate insightful news articles based on your selected topic.")

# # Function to truncate text for summaries
# def truncate_text(text: str, words: int) -> str:
#     return " ".join(text.split()[:words])

# # Class to simulate article summarization
# class Summarizer:
#     def __init__(self, model, length):
#         self.model = model
#         self.length = length
    
#     def run(self, text):
#         # Return a truncated snippet for demonstration; integrate with a real ML model for production
#         return f"Summarized {self.length} words from: {text[:100]}..."

# # Class to simulate article writing
# class Writer:
#     def __init__(self, model):
#         self.model = model

#     def run(self, article_draft):
#         for i in range(0, len(article_draft), 100):
#             yield f"Writing... {article_draft[i:i+100]}"

# # Function to fetch article content from a URL using BeautifulSoup
# def fetch_article_content(url: str) -> Optional[str]:
#     try:
#         response = requests.get(url)
#         soup = BeautifulSoup(response.content, 'html.parser')
#         paragraphs = soup.find_all(['p'])
#         article_text = "\n".join([para.get_text() for para in paragraphs])
#         return article_text
#     except Exception as e:
#         st.error(f"Error fetching content from {url}: {e}")
#         return None

# def main() -> None:
#     # Sidebar Configuration
#     st.sidebar.header("🔧 Settings")
#     st.sidebar.markdown("Customize your news article generation below:")

#     summary_model = st.sidebar.selectbox(
#         "Select Summary Model", options=["llama3-8b-8192", "mixtral-8x7b-32768", "llama3-70b-8192"], help="Choose your summary model"
#     )
#     writer_model = st.sidebar.selectbox(
#         "Select Writer Model", options=["llama3-70b-8192", "llama3-8b-8192", "mixtral-8x7b-32768"], help="Choose your writing model"
#     )

#     # Research Options
#     st.sidebar.markdown("### Research Options")
#     num_search_results = st.sidebar.slider(
#         ":sparkles: Number of Search Results", min_value=3, max_value=20, value=7
#     )
#     per_article_summary_length = st.sidebar.slider(
#         ":sparkles: Summarization Length", min_value=100, max_value=2000, value=800, step=100
#     )
#     news_summary_length = st.sidebar.slider(
#         ":sparkles: Length of Draft", min_value=1000, max_value=10000, value=5000, step=100
#     )

#     article_topic = st.text_input(
#         ":spiral_calendar_pad: Enter a topic", value="Hashicorp IBM"
#     )
#     write_article = st.button("Generate Article", use_container_width=True)

#     if write_article:
#         with st.spinner("Fetching News..."):
#             ddgs = DDGS()
#             news_results = []
#             results = ddgs.news(keywords=article_topic, max_results=num_search_results)
#             for r in results:
#                 if "url" in r:
#                     article_text = fetch_article_content(r["url"])
#                     if article_text:
#                         r["text"] = article_text
#                         news_results.append(r)

#         if news_results:
#             news_summary = ""
#             summarizer = Summarizer(model=summary_model, length=per_article_summary_length)

#             with st.spinner("Summarizing News..."):
#                 for news_result in news_results:
#                     news_summary += f"### {news_result['title']}\n\n"
#                     news_summary += f"- Date: {news_result.get('date', 'Unavailable')}\n"
#                     news_summary += f"- URL: {news_result['url']}\n"
#                     summary = summarizer.run(news_result["text"])
#                     summary = truncate_text(summary, news_summary_length) if len(summary.split()) > news_summary_length else summary
#                     news_summary += f"#### Summary\n\n{summary}\n\n---\n"

#             article_draft = f"# Topic: {article_topic}\n\n## Summary of News Articles\n\n{news_summary}\n"

#             with st.spinner("Drafting Article..."):
#                 writer = Writer(model=writer_model)
#                 final_report = ""
#                 for delta in writer.run(article_draft):
#                     final_report += delta
#                     st.markdown(final_report)

#         else:
#             st.write("No news articles found. Please try a different topic.")

#     # Restart button
#     st.sidebar.markdown("---")
#     if st.sidebar.button("Restart", use_container_width=True):
#         st.experimental_rerun()

# # Run the main function
# main()



import nest_asyncio
import requests
from typing import Optional
import streamlit as st
from duckduckgo_search import DDGS
from bs4 import BeautifulSoup

# Apply changes for asynchronous operation
nest_asyncio.apply()

# Set the configuration for the Streamlit app
st.set_page_config(
    page_title="Professional News Article Generator",
    page_icon=":pencil:",
    layout="wide"  # Use a wide layout for a spacious interface
)

# Title and Description
st.title("📝 Professional News Article Generator")
st.write("Generate insightful news articles based on your selected topic.")

# Function to truncate text for summaries
def truncate_text(text: str, words: int) -> str:
    return " ".join(text.split()[:words])

# Class to simulate article summarization
class Summarizer:
    def __init__(self, model, length):
        self.model = model
        self.length = length
    
    def run(self, text):
        # Simulate summarization
        return f"Summarized {self.length} words from: {text[:100]}..."

# Function to fetch article content from a URL using BeautifulSoup
def fetch_article_content(url: str) -> Optional[str]:
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.content, 'html.parser')
        paragraphs = soup.find_all(['p'])
        article_text = "\n".join([para.get_text() for para in paragraphs])
        return article_text
    except Exception as e:
        st.error(f"Error fetching content from {url}: {e}")
        return None

def main() -> None:
    # Sidebar Configuration
    st.sidebar.header("🔧 Settings")
    summary_model = st.sidebar.selectbox(
        "Select Summary Model", options=["llama3-8b-8192", "mixtral-8x7b-32768", "llama3-70b-8192"], help="Choose your summary model"
    )
    
    # Research Options
    num_search_results = st.sidebar.slider(
        ":sparkles: Number of Search Results", min_value=3, max_value=20, value=7
    )
    per_article_summary_length = st.sidebar.slider(
        ":sparkles: Summarization Length", min_value=100, max_value=2000, value=800, step=100
    )

    article_topic = st.text_input(
        ":spiral_calendar_pad: Enter a topic", value="Hashicorp IBM"
    )
    write_article = st.button("Generate Article", use_container_width=True)

    if write_article:
        with st.spinner("Fetching News..."):
            ddgs = DDGS()
            news_results = []
            results = ddgs.news(keywords=article_topic, max_results=num_search_results)
            for r in results:
                if "url" in r:
                    article_text = fetch_article_content(r["url"])
                    if article_text:
                        r["text"] = article_text
                        news_results.append(r)

        if news_results:
            news_summary = ""
            summarizer = Summarizer(model=summary_model, length=per_article_summary_length)

            with st.spinner("Summarizing News..."):
                for news_result in news_results:
                    news_summary += f"### {news_result['title']}\n\n"
                    news_summary += f"- Date: {news_result.get('date', 'Unavailable')}\n"
                    summary = summarizer.run(news_result["text"])
                    news_summary += f"#### Summary\n\n{summary}\n\n---\n"

            # Final Output Format
            st.subheader("Generated Article")
            st.write("**Title:**")  
            st.write(article_topic)

            st.write("**Subtitles:**")  
            st.write("- Subtitle 1")  # Replace with actual subtitles if needed
            st.write("- Subtitle 2")
            st.write("- Subtitle 3")

            st.write("**Summary:**")  
            st.write(news_summary)

            st.write("**Important Points:**")  
            st.write("- Point 1")  # Replace with extracted important points
            st.write("- Point 2")
            st.write("- Point 3")

            st.write("**Conclusion:**")  
            st.write("Your conclusion here.")  # Replace with a final conclusion

        else:
            st.write("No news articles found. Please try a different topic.")

    # Restart button
    st.sidebar.markdown("---")
    if st.sidebar.button("Restart", use_container_width=True):
        st.experimental_rerun()

# Run the main function
main()