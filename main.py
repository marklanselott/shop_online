from st_pages import add_page_title, get_nav_from_toml
from dotenv import load_dotenv; load_dotenv()
import streamlit as st

nav = get_nav_from_toml(".streamlit/pages.toml")
st.set_page_config(layout="wide")
pg = st.navigation(nav)
# add_page_title(pg)

# check_login()
pg.run()