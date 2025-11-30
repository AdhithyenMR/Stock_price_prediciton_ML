import pandas as pd
import numpy as np
import streamlit as st
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.naive_bayes import GaussianNB
import matplotlib.pyplot as plt
import seaborn as sns


# ----------------------data set --------------------

# reqading the data

apple_data = pd.read_csv('C:/Users/ADHITHYEN M R/OneDrive/Desktop/Stock_Price_Prediction/Data_stocks/AAPL.csv')
a_exprs_data = pd.read_csv('C:/Users/ADHITHYEN M R/OneDrive/Desktop/Stock_Price_Prediction/Data_stocks/AXP.csv')
boeing_data = pd.read_csv('C:/Users/ADHITHYEN M R/OneDrive/Desktop/Stock_Price_Prediction/Data_stocks/BA.csv')
cisco_data = pd.read_csv('C:/Users/ADHITHYEN M R/OneDrive/Desktop/Stock_Price_Prediction/Data_stocks/CSCO.csv')
disney_data = pd.read_csv('C:/Users/ADHITHYEN M R/OneDrive/Desktop/Stock_Price_Prediction/Data_stocks/DIS.csv')
IBM_data = pd.read_csv('C:/Users/ADHITHYEN M R/OneDrive/Desktop/Stock_Price_Prediction/Data_stocks/IBM.csv')
JPM_data = pd.read_csv('C:/Users/ADHITHYEN M R/OneDrive/Desktop/Stock_Price_Prediction/Data_stocks/JPM.csv')
tesla_data = pd.read_csv('C:/Users/ADHITHYEN M R/OneDrive/Desktop/Stock_Price_Prediction/Data_stocks/tesla.csv')          




# converting it into data frame

apple_df = pd.DataFrame(apple_data)
amr_xpres_df = pd.DataFrame(a_exprs_data)
boeing_df = pd.DataFrame(boeing_data)
cisco_df = pd.DataFrame(cisco_data)
disney_df = pd.DataFrame(disney_data)
IBM_df = pd.DataFrame(IBM_data)
JPM_df = pd.DataFrame(JPM_data)
tesla_df = pd.DataFrame(tesla_data)

# a list with all data frame variable

data_frames = [apple_df, amr_xpres_df, boeing_df, cisco_df, disney_df, IBM_df, JPM_df,tesla_df]


# check for missin values
# """

# for i in data_frames:

#     print(i.isna().sum())

# # we are moving forward after we found out that there re no missing values
# """


# next we are adding col volatality and risk level 
# """
# Volatality 
# -----------
# df['volatile] = df['close'].pct_change().rolling(10).std()
# pct_change() :-  (today_close - yesterday_close) / yesterday_close
# rolling(10) just select the first 10 fows for more accuracy
# std() find the std diviation 

# Risk level 
# -----------

# if volatality > 0.02 high , if it is > 0.01 medium else low

# """

for i in data_frames:

    # creating column volatality
    i['Volatality'] = i['Close'].pct_change().rolling(10).std()

    # creating column risk level
    i["Risk level"] = i['Volatality'].apply(lambda n : "High" if n > 0.02 else "Medium" if n > 0.01 else "Low")



# since the  dates are in type object we want to change that to date time

#print(IBM_df.dtypes)

for i in data_frames:

    i['Date'] = pd.to_datetime(i['Date'])


# for i in data_frames:

#    print( i['Date'].dtype)




# -----------------------------Streamlit start ------------------------


# Title := in tittle we can use html and css

st.markdown("""
<div>
<h1 style="color:#00ff99; text-align:center; font-size :3.5rem ">Know Your Stocks</h1>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div>
<h2 style= "color:#00D9F5; text-align:center;">Choose your stock</h2>
</div>
""",unsafe_allow_html= True)


stock_names = {"Apple":apple_df, 
               "American Express" : amr_xpres_df,
               "Boeing Airways": boeing_df,
               "Cisco" : cisco_df,
               "Disney" : disney_df,
               "IBM" : IBM_df,
               "J. P. Morgan" : JPM_df,
               "Tesla" : tesla_df}




# button css-------------
st.markdown("""
<style>
.stButton>button {
    background: linear-gradient(to right, #00ff99, #1E90FF);
    color: white;
    border-radius: 12px;
    padding: 12px 20px;
    font-size: 18px;
    border: none;
    margin: 5px 0px;
    width: 220px;
    height: 60px;
    margin : 10px
}
.stButton>button:hover {
    opacity: 0.85;
}
</style>
""", unsafe_allow_html=True)


# --------since we cant use nested button we use session in streamlit-------------------

#----------session for stock choose button------------

if "selected_stock" not in st.session_state:
    st.session_state["selected_stock"] = None

#---------session for stock prediction--------
if "price_predict_mode" not in st.session_state:
    st.session_state["price_predict_mode"] = False

#-------risk prediction session button----------
if "risk_predict_mode" not in st.session_state:
    st.session_state["risk_predict_mode"] = False


# why do we need this ,as we are only creating buttons for exisiting stocks ?
# ans :- it is done so because when the page loads first  no button is clicked ti will show 
#         the following error "NameError: selected_stock is not defined" , with the above line
#         it can be avoided


# stock choosing button
cols = st.columns(2)

count = 0
for i in stock_names.keys():
    with cols[count % 2]:
        if st.button(i):
            st.session_state["selected_stock"] = i
    count += 1






#--------------------------------------stock detail page ----------------------------------------



if st.session_state["selected_stock"]:
    selected_stock = st.session_state["selected_stock"]
    df = stock_names[selected_stock]


    st.success(f"Selected Stock: {selected_stock}")

    #-------------------------price chart---------------------


    st.markdown("""
                <div>
                <h2 style= "color:#00D9F5; text-align:center;">Trend Chart</h2>
                </div>
                """,unsafe_allow_html= True)
    

    fig, chart = plt.subplots(figsize = (10,4))
    sns.lineplot(data=df, x="Date", y="Close", ax=chart, color="cyan")
    chart.set_title(f"{selected_stock} Close Price Trend (Seaborn)")
    st.pyplot(fig)

    col_a,col_b,col_c = st.columns(3) # to separate the columns

    #-----------------latest price----------------------

    with col_a:

        latest_close = df["Close"].iloc[-1]

        st.markdown(f"""
        <div style="
            background:#1e1e1e;
            padding:18px;
            border-radius:18px;
            height:100px;
            width:230px;
            border:1px solid #00ff99;
        ">
            <div style="color:#00ff99; font-size:15px;">Latest Close Price</div>
            <div style="color:white; font-size:20px; margin-top:5px;">
                ${latest_close:.2f}
            </div>
        </div>
        """, unsafe_allow_html=True)


    #-----------------Shortterm investment--------------------
    def get_risk_color(risk):
        if risk == "High":
            return "#FF4C4C"   
        elif risk == "Medium":
            return "#FFA500"   
        else:
            return "#00FF99"   
        


    with col_b:
        
        df["Short_Term_Vol"] = df["Close"].pct_change().rolling(10).std()

        df["Short_Term_Risk"] = df["Short_Term_Vol"].apply(lambda n: "High" if n > 0.03 else "Medium" if n > 0.015 else "Low")

        short_term = df["Short_Term_Risk"].iloc[-1]

        color = get_risk_color(short_term)


        st.markdown(f"""
        <div style="
            background:#1e1e1e;
            padding:18px;
            border-radius:18px;
            height:100px;
            width:230px;
            border:1px solid {color};
        ">
            <div style="color:{color}; font-size:15px;">Short Term Investment Risk</div>
            <div style="color:{color}; font-size:20px; margin-top:5px;">
                {short_term}
            </div>
        </div>
        """, unsafe_allow_html=True)

    #----------------long term risk-------------------------
    with col_c:
        
        df["Long_Term_Vol"] = df["Close"].pct_change().rolling(500).std()
        
        df["Long_Term_Risk"] = df["Long_Term_Vol"].apply(lambda n: "High" if n > 0.02 else "Medium" if n > 0.01 else "Low")

        long_term = df["Long_Term_Risk"].iloc[-1]

        color = get_risk_color(long_term)


        st.markdown(f"""
        <div style="
            background:#1e1e1e;
            padding:18px;
            border-radius:18px;
            height:100px;
            width:230px;
            border:1px solid {color};
        ">
            <div style="color:{color}; font-size:15px;">Long Term Investment Risk</div>
            <div style="color:{color}; font-size:20px; margin-top:5px;">
                {long_term}
            </div>
        </div>
        """, unsafe_allow_html=True)

        

    col1,col2 = st.columns(2) # to separate the columns

    #----------- price prediction-----------------------------

    with col1:

        if st.button("Predict Price"):
            st.session_state["price_predict_mode"] = True

        if st.session_state["price_predict_mode"]:

            f_date = st.date_input("Select the future date")# future date

            if st.button("Predict"):


                df_sorted = df.sort_values("Date")
                df_sorted["Days"] = (df_sorted["Date"] - df_sorted["Date"].min()).dt.days


                #SPLIT target and input
                X = df_sorted[['Days']] # input
                Y = df.loc[:,'Close'] # target

                le = LinearRegression()
                model = le.fit(X,Y)

                future_days = (pd.to_datetime(f_date) - df_sorted["Date"].min()).days

                predicted_price = model.predict([[future_days]])[0]

                st.success(f"Predicted Price on {f_date}: **${predicted_price:.2f}**")



    #----------------------------Risk prediction-------------------------------

    with col2:

        if st.button("Check risk"):
            st.session_state["risk_predict_mode"] = True

        if st.session_state["risk_predict_mode"]:

            df["Close_bin"] = pd.cut(df["Close"], bins = 3, labels= ["Low", "Medium", "High"])
            df["Volume_bin"] = pd.cut(df["Volume"], bins= 3, labels= ["Low", "Medium", "Heigh"])

            # encoding the columns
            # we are calling different obj for le is to prevent over-writing

            le_close = LabelEncoder()
            le_vol = LabelEncoder()
            le_risk = LabelEncoder()

            df["Close_bin_enc"] = le_close.fit_transform(df["Close_bin"])
            df["Volume_bin_enc"] = le_vol.fit_transform(df["Volume_bin"])
            df["Risk_enc"] = le_risk.fit_transform(df["Risk level"])

            # spliting input and target

            X = df[["Close_bin_enc","Volume_bin_enc"]]
            Y = df["Risk_enc"]

            X_train, X_test, Y_train, Y_test = train_test_split(X,Y, test_size= 0.3)

            gnb = GaussianNB()

            model = gnb.fit(X_train,Y_train)

            latest_close = df["Close"].iloc[-1]
            latest_volume = df["Volume"].iloc[-1]

            close_cat = pd.cut([latest_close], bins=3,labels=["Low", "Medium", "High"])[0]
            vol_cat = pd.cut([latest_volume], bins=3, labels=["Low", "Medium", "High"])[0]

            c_enc = le_close.transform([close_cat])[0]
            v_enc = le_vol.transform([vol_cat])[0]

            pred_enc = model.predict([[c_enc, v_enc]])[0]
            pred_label = le_risk.inverse_transform([pred_enc])[0]

            
            st.success(f"Predicted Risk Level: **{pred_label}**")
