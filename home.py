import streamlit as st

def display():
    st.markdown(
        '<style>h1{font-family: "Bruno Ace SC", cursive; border-bottom: 2px solid red;display: inline-block;}</style>',
        unsafe_allow_html=True
    )
    st.title("Forex Data")

    # Center the TradingView widget using columns
    col1, col2, col3 = st.columns([1, 10, 1])

    with col2:
        html_code = """
        <!-- TradingView Widget BEGIN -->
        <div class="tradingview-widget-container">
          <div id="tradingview_54d87"></div>
          <script type="text/javascript" src="https://s3.tradingview.com/tv.js"></script>
          <script type="text/javascript">
          new TradingView.widget({
            "width": "100%",
            "height": 610,
            "symbol": "FX:EURUSD",
            "interval": "1",
            "timezone": "Etc/UTC",
            "theme": "dark",
            "style": "1",
            "locale": "en",
            "toolbar_bg": "#f1f3f6",
            "enable_publishing": false,
            "allow_symbol_change": true,
            "container_id": "tradingview_54d87"
          });
          </script>
        </div>
        <!-- TradingView Widget END -->
        """
        st.components.v1.html(html_code, height=620)
