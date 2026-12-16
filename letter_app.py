import base64

from pathlib import Path

 

import streamlit as st

import streamlit.components.v1 as components

 

st.set_page_config(page_title="A Letter for You", page_icon="✉", layout="wide")

 

if "opened" not in st.session_state:

    st.session_state.opened = False

 

# envelope_svg = Path(__file__).with_name("white_envelope.svg").read_text(encoding="utf-8")

# envelope_image = base64.b64encode(envelope_svg.encode("utf-8")).decode("utf-8")

 

st.markdown(

    """

    <style>

        .stApp {

            background: radial-gradient(circle at 50% 35%, #fff7e6 0%, #f6e2bf 55%, #d6b587 100%);

        }

        .block-container {

            max-width: none;

            padding: 0;

        }

        .letter {

            width: min(850px, 94vw);

            min-height: min(560px, 76vh);

            margin: 0 auto;

            padding: clamp(2.5rem, 7vw, 5rem);

            box-sizing: border-box;

            background: #fffdf5;

            border: 1px solid #dfcda9;

            border-radius: 4px;

            box-shadow: 0 18px 50px rgba(86, 48, 22, 0.25);

            color: #382416;

            font-family: Georgia, serif;

            font-size: clamp(1.1rem, 2.2vw, 1.35rem);

            line-height: 1.8;

        }

        .opened-layout {

            min-height: 100vh;

            display: flex;

            flex-direction: column;

            justify-content: center;

            align-items: center;

        }

        .title {

            font-family: Georgia, serif;

            font-size: clamp(1.8rem, 4vw, 3rem);

            color: #52351f;

            text-align: center;

            margin-bottom: 1.5rem;

        }

        .signature {

            margin-top: 2rem;

            font-style: italic;

            font-size: 1.25em;

        }

    </style>

    """,

    unsafe_allow_html=True,

)

 

if not st.session_state.opened:

    components.html(

        f"""

        <style>

            * {{ box-sizing: border-box; }}

            body {{

                margin: 0;

                min-height: 100vh;

                display: flex;

                justify-content: center;

                align-items: center;

                font-family: Georgia, serif;

            }}

            .hero {{

                display: flex;

                flex-direction: column;

                align-items: center;

                text-align: center;

                color: #52351f;

            }}

            h1 {{

                font-size: clamp(1.8rem, 4vw, 3rem);

                font-weight: normal;

                margin: 0 0 0.25rem;

            }}

            p {{

                margin: 0 0 2rem;

                font-family: sans-serif;

                font-size: 1.05rem;

                opacity: 0.75;

            }}





        </style>

        <div class="hero">

            <h1>Umas dicas, caso ainda não te tenhas apercebido</h1>
            <p></p>
            <p>A caixa que recebeste tem um duplo fundo.</p>
            <p><b>Nota:</b> Peço desculpa por não ter seguido a tendência atual e por não ter utilizado uma Power App.</p>

        </div>

        """,

        height=760,

    )

    st.markdown(

        """

        <style>

            div[data-testid="stButton"] {

                position: fixed;

                top: 50%;

                left: 50%;

                transform: translate(-50%, -50%);

                z-index: 10;

                width: 540px;

                padding: 0;

                border: 0;

                background: transparent;

            }

            

        </style>

        """,

        unsafe_allow_html=True,

    )


else:

    st.markdown(

        """

        """,

        unsafe_allow_html=True,

    )
