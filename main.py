# main.py
import streamlit as st
from scrape import scrape_website, extract_body_content, clean_body_content, split_dom_content
from parse import parse_with_ollama

st.title("AI Web Scraper")

url = st.text_input("Enter a Website URL:")

if st.button("Scrape Site"):
    st.write("Scraping the website...")
    
    html = scrape_website(url)

    if html is None:
        st.error("Failed to scrape site.")
    else:
        body = extract_body_content(html)
        cleaned = clean_body_content(body)

        st.session_state.dom_content = cleaned

        with st.expander("View DOM Content"):
            st.text_area("DOM Content", cleaned, height=300)

if "dom_content" in st.session_state:
    parse_description = st.text_area("Describe what you want to parse:")

    if st.button("Parse Content"):
        if parse_description.strip() == "":
            st.warning("Please enter what you want to parse.")
        else:
            chunks = split_dom_content(st.session_state.dom_content)
            st.write("Parsing...")

            result = parse_with_ollama(chunks, parse_description)
            st.write(result)
