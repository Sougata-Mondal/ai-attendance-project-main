import streamlit as st
from supabase import Client, create_client


def _load_supabase_client() -> Client:
    """Validate Supabase secrets and initialize the Supabase client."""
    try:
        supabase_url = str(st.secrets["SUPABASE_URL"]).strip().rstrip("/")
        supabase_key = str(st.secrets["SUPABASE_KEY"]).strip()
    except Exception:
        st.error(
            "Missing `SUPABASE_URL` or `SUPABASE_KEY` in Streamlit Secrets "
            "(`.streamlit/secrets.toml` locally or App Settings → Secrets on Streamlit Cloud)."
        )
        st.stop()

    if (
        not supabase_url
        or not supabase_key
        or "your-project-ref" in supabase_url
        or "your-supabase-" in supabase_key
        or not supabase_url.startswith(("https://", "http://"))
    ):
        st.error(
            "Invalid `SUPABASE_URL` or `SUPABASE_KEY` in Streamlit Secrets. "
            "Use your real Supabase Project URL (`https://<project-ref>.supabase.co`) and API key."
        )
        st.stop()

    return create_client(supabase_url, supabase_key)


supabase: Client = _load_supabase_client()