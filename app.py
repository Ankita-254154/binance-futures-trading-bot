import streamlit as st
import pandas as pd
import logging
from bot.client import get_client
from bot.orders import place_order
from bot.logging_config import setup_logger

# Setup logger
logger = setup_logger()

st.set_page_config(
    page_title="Binance Futures Bot",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Hide Streamlit specific UI elements (Hamburger menu, Deploy button, Footer)
hide_streamlit_style = """
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
</style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

def load_logs():
    try:
        with open("trading_bot.log", "r") as f:
            lines = f.readlines()
            return [line.strip() for line in lines[-20:]] # Last 20 lines
    except FileNotFoundError:
        return ["No logs found."]

def main():
    st.title("🚀 Binance Futures Trading Bot")
    st.markdown("---")

    # Sidebar Configuration
    st.sidebar.header("⚙️ Configuration")
    mock_mode = st.sidebar.checkbox("Mock Mode (Simulation)", value=True, help="Run without real API calls.")
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("This bot connects to Binance Futures Testnet (or mocks it).")

    # Main Layout
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("Place Order")
        with st.form("order_form"):
            c1, c2 = st.columns(2)
            with c1:
                symbol = st.text_input("Symbol", value="BTCUSDT").upper()
                order_side = st.selectbox("Side", ["BUY", "SELL"])
            
            with c2:
                order_type = st.selectbox("Type", ["MARKET", "LIMIT"])
                quantity = st.number_input("Quantity", min_value=0.001, value=0.001, format="%.3f")

            price_input = st.number_input("Price (USDT)", min_value=0.1, value=50000.0)
            price = price_input if order_type == "LIMIT" else None

            if order_type == "MARKET":
                st.caption("ℹ️ Price is disabled for Market orders.")

            submitted = st.form_submit_button("Place Order", use_container_width=True, type="primary")

            if submitted:
                try:
                    with st.spinner(f"Placing {order_side} {order_type} order..."):
                        client = get_client(mock=mock_mode)
                        response = place_order(
                            client=client,
                            symbol=symbol,
                            side=order_side,
                            order_type=order_type,
                            quantity=quantity,
                            price=price
                        )
                    
                    st.success(f"✅ Order Placed Successfully! ID: {response.get('orderId')}")
                    
                    # Display Order Details nicely
                    st.json(response, expanded=False)

                except Exception as e:
                    st.error(f"❌ Failed to place order: {e}")

    with col2:
        st.subheader("📜 Recent Logs")
        if st.button("Refresh Logs"):
            st.rerun()
        
        logs = load_logs()
        log_text = "\n".join(logs)
        st.text_area("Log Output", log_text, height=400, disabled=True)

if __name__ == "__main__":
    main()
