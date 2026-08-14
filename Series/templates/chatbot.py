# chatbot_logic.py
import random

def get_ai_analysis(user_query, price, change):
    """
    Analyzes the user's message alongside real-time data to provide 
    a 'predictive' technical opinion.
    """
    query = user_query.lower()
    
    # Custom prediction logic based on real-time volatility
    if "predict" in query or "future" in query:
        if change > 1.5:
            prediction = f"Current BTC strength is high (+{change}%). Technical indicators suggest a 'Strong Buy' as we approach overhead resistance."
        elif change < -1.5:
            prediction = f"BTC is seeing selling pressure ({change}%). I predict a short-term consolidation before the next support level is tested."
        else:
            prediction = f"Volatility is low. The graph shows a sideways trend. Prediction: Neutral for the next 12 hours."
        return prediction

    # General Analysis Assistance
    if "help" in query or "how" in query:
        return "I can help you interpret the TradingView chart! Try asking: 'What is your prediction for BTC?'"

    return f"I'm monitoring BTC at ${price}. You can ask me to predict the trend based on the current graph!"